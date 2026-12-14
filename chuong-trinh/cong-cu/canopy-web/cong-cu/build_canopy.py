"""Sinh dữ liệu web Canopy 120 ngày (window.SD) từ khung Canopy (canopy-a/b/c.json, nhánh canopy-khung-1412).
Đừng sửa tay canopy-data.js: sửa khung rồi chạy lại.

    python3 cong-cu/build_canopy.py <thư mục kho hoc.mot.lan.duoc.hai.ngon.ngu>

- Cùng khuôn dữ liệu với web Seedling (who, days, map, lop, vi, vi_a, aumap, bg…) để dùng lại lõi web.
- Tranh / giọng: dùng lại của Seedling, Little Seed khi trùng chữ; mục mới lấy từ lô Canopy đợt 1
  (tai-nguyen/cp/tu/*.webp, tai-nguyen/cp/giong/*.mp3) nếu file đã có; chưa có thì thẻ dùng biểu tượng,
  giọng Anh – Trung tạm dùng giọng máy của trình duyệt (lõi web tự làm).
- Pinyin: luôn sinh lại bằng chuong-trinh/cong-cu/pinyin_chuan.py (CC-CEDICT), không lấy pinyin gõ tay trong khung.
- Lời thầy Nam: Anh – Trung (loi_thay_en_zh.json); tiếng Việt chỉ ở cầu nối, dạng bài mới, dạng đề lần đầu (≤30%).
"""
import json, os, re, sys, hashlib, collections

KHO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '../hoc.mot.lan.duoc.hai.ngon.ngu')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CC = os.path.join(KHO, 'chuong-trinh', 'cong-cu')
DOT1 = os.path.join(CC, 'canopy-dot1')
sys.path.insert(0, CC)
from pinyin_chuan import py as _py   # noqa: E402

HAN = re.compile(r'[一-鿿]')
TONE = 'āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü'
VI_CH = re.compile(r'[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]', re.I)


def py(z, sentence=False):
    """pinyin theo từ điển; tên riêng Latin (Bông, Leo…) giữ nguyên; câu thì viết hoa chữ đầu."""
    parts = re.split(r'([A-Za-zÀ-ỹ][A-Za-zÀ-ỹ\' ]*[A-Za-zÀ-ỹ]|[A-Za-zÀ-ỹ])', z)
    out = []
    for p in parts:
        if not p:
            continue
        if HAN.search(p):
            out.append(_py(p, noi=True))
        else:
            out.append(p)
    s = re.sub(r'\s+', ' ', ' '.join(out)).strip()
    s = re.sub(r'["“”‘’]', '', s)
    s = re.sub(r'\s+([,.!?;:])', r'\1', s).strip()
    if sentence and s:
        s = s[0].upper() + s[1:]
        s = re.sub(r'([.!?]\s+)([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])', lambda m: m.group(1) + m.group(2).upper(), s)
    return s


def zh_punct(s):
    return s.replace(',', '，').replace('?', '？').replace('!', '！')


# ---------------------------------------------------------------- nguồn
rows = []
for f in 'abc':
    rows += json.load(open(os.path.join(CC, 'khung', 'grid', 'out', f'canopy-{f}.json')))['rows']
WEB = {}
for r in rows:
    for w in r['web']:
        WEB[w['ngay']] = (r, w)
assert sorted(WEB) == list(range(1, 121)), 'khung phải đủ 120 ngày'

OLD = json.load(open(os.path.join(ROOT, 'cong-cu', 'nguon', 'kho_the_cu.json')))
LT = json.load(open(os.path.join(DOT1, 'loi_thay_en_zh.json')))
CAUNOI_VI = {}
for ln in open(os.path.join(DOT1, 'loi_thay_vi_caunoi.txt'), encoding='utf8'):
    if '|' in ln and not ln.startswith('#'):
        k, v = ln.rstrip('\n').split('|', 1)
        CAUNOI_VI[int(k)] = v
VI_KHAC = {}
for ln in open(os.path.join(DOT1, 'loi_thay_vi_khac.txt'), encoding='utf8'):
    if '|' in ln and not ln.startswith('#'):
        k, v = ln.rstrip('\n').split('|', 1)
        VI_KHAC[k] = v
DOT1_MUC = json.load(open(os.path.join(DOT1, 'dot1_muc.json')))
TRANH = json.load(open(os.path.join(DOT1, 'tranh_list.json')))   # {'tu': {en: mô tả}, 'cum': {...}}


def mp(p):   # đường dẫn tài nguyên cũ → đường dẫn trong kho canopy
    if not p:
        return ''
    if p.startswith('seedling/'):
        return p[len('seedling/'):]
    return p   # little-seed/… giữ nguyên (dong_goi.py chép sang kho canopy cùng đường dẫn)


def src_of(rel):
    """file trong kho canopy, hoặc file gốc ở web Seedling / Little Seed (sẽ được chép sang khi đóng gói)."""
    if not rel:
        return ''
    for base in (os.path.join(ROOT, rel), os.path.join(KHO, rel) if rel.startswith('little-seed/') else '',
                 os.path.join(KHO, 'seedling', rel)):
        if base and os.path.exists(base):
            return base
    return ''


def has_file(rel):
    return bool(src_of(rel))


# thẻ cũ: tra theo chữ Anh, chữ Trung
EN_OLD, ZH_OLD = {}, {}
for c in OLD['cards']:
    k = c['en'].strip().lower().rstrip('!.?')
    zk = re.sub(r'[！。？，、\s]', '', c['zh'])
    for d, key in ((EN_OLD, k), (ZH_OLD, zk)):
        if not key:
            continue
        cur = d.get(key)
        score = (bool(c['img']), bool(c['a_en']), bool(c['a_zh']))
        if not cur or score > cur[0]:
            d[key] = (score, c)
AU_OLD = {k: mp(v) for k, v in OLD['aumap'].items()}

# lô Canopy đợt 1: mục → id giọng; tranh từ/cụm → tên file
CLIP = {}
cm = os.path.join(ROOT, 'tai-nguyen', 'cp', 'giong', 'clip_map.json')
if os.path.exists(cm):
    CLIP = json.load(open(cm))
AU_NEW = {}
for m in DOT1_MUC:
    f = CLIP.get(m['id'])
    if f:
        AU_NEW[m['lang'] + ':' + m['text']] = 'tai-nguyen/cp/giong/' + f


def slug(s):
    s = re.sub(r"[^a-z0-9]+", '_', s.lower()).strip('_')
    return s or hashlib.md5(s.encode()).hexdigest()[:8]


def img_new(en):
    rel = f'tai-nguyen/cp/tu/{slug(en)}.webp'
    return rel if has_file(rel) else ''


def audio(lang, text):
    t = text.strip()
    for k in (lang + ':' + t, lang + ':' + t.rstrip('!.?！。？')):
        if k in AU_NEW and has_file(AU_NEW[k]):
            return AU_NEW[k]
        if k in AU_OLD and has_file(AU_OLD[k]):
            return AU_OLD[k]
    return ''


# biểu tượng tạm cho thẻ chưa có tranh (lô tranh đợt 1 sẽ thay)
EMO = {
    'monday': '📅', 'tuesday': '📅', 'wednesday': '📅', 'thursday': '📅', 'friday': '📅', 'saturday': '🎉', 'sunday': '☀️',
    'week': '🗓️', 'weekend': '🎉', 'day': '📅', 'today': '📅', 'calendar': '📆', 'month': '📆', 'date': '📆', 'year': '📆',
    'clock': '🕰️', "o'clock": '🕐', 'time': '⏰', 'morning': '🌅', 'afternoon': '🌤️', 'evening': '🌇', 'night': '🌙',
    'birthday': '🎂', 'cake': '🎂', 'candle': '🕯️', 'party': '🥳', 'present': '🎁', 'card': '💌', 'balloon': '🎈',
    'breakfast': '🥣', 'lunch': '🍱', 'dinner': '🍲', 'get up': '⏰', 'go to bed': '🛏️', 'bed': '🛏️', 'wash': '🧼', 'brush': '🪥',
    'homework': '📝', 'school': '🏫', 'class': '🧑‍🏫', 'lesson': '📚', 'teacher': '🧑‍🏫', 'book': '📖', 'read': '📖', 'question': '❓',
    'hobby': '🎨', 'sing': '🎤', 'singing': '🎤', 'song': '🎵', 'music': '🎵', 'dance': '💃', 'draw': '✏️', 'paint': '🎨', 'painting': '🖼️',
    'piano': '🎹', 'guitar': '🎸', 'football': '⚽', 'basketball': '🏀', 'badminton': '🏸', 'tennis': '🎾', 'swim': '🏊', 'pool': '🏊',
    'sport': '🏅', 'skateboarding': '🛹', 'kite': '🪁', 'camera': '📷', 'photo': '📷', 'game': '🎲', 'ball': '⚽', 'throw': '🤾',
    'home': '🏠', 'house': '🏠', 'park': '🌳', 'zoo': '🦁', 'shop': '🏪', 'store': '🏪', 'cinema': '🎬', 'library': '📚',
    'hospital': '🏥', 'restaurant': '🍽️', 'place': '📍', 'beach': '🏖️', 'sand': '🏖️', 'shell': '🐚', 'mirror': '🪞', 'bathroom': '🛁',
    'doctor': '🩺', 'nurse': '👩‍⚕️', 'driver': '🚗', 'farmer': '🧑‍🌾', 'chef': '👨‍🍳', 'cook': '👨‍🍳', 'student': '🧒', 'police': '👮',
    'job': '💼', 'work': '💼', 'worker': '👷', 'pilot': '🧑‍✈️',
    'car': '🚗', 'bus': '🚌', 'bike': '🚲', 'bicycle': '🚲', 'train': '🚆', 'plane': '✈️', 'boat': '⛵', 'ship': '🚢', 'truck': '🚚',
    'lorry': '🚚', 'motorbike': '🏍️', 'taxi': '🚕', 'walk': '🚶', 'helicopter': '🚁', 'road': '🛣️', 'street': '🛣️',
    'lion': '🦁', 'tiger': '🐯', 'monkey': '🐒', 'elephant': '🐘', 'giraffe': '🦒', 'zebra': '🦓', 'bear': '🐻', 'hippo': '🦛',
    'crocodile': '🐊', 'snake': '🐍', 'panda': '🐼', 'polar bear': '🐻‍❄️', 'kangaroo': '🦘', 'animal': '🐾',
    'pig': '🐖', 'chicken': '🐔', 'cow': '🐄', 'sheep': '🐑', 'goat': '🐐', 'horse': '🐴', 'duck': '🦆', 'dog': '🐕', 'cat': '🐈',
    'rabbit': '🐇', 'mouse': '🐭', 'bird': '🐦', 'fish': '🐟', 'frog': '🐸', 'spider': '🕷️', 'bee': '🐝', 'farm': '🚜', 'barn': '🛖',
    'egg': '🥚', 'milk': '🥛', 'tree': '🌳', 'flower': '🌸', 'grass': '🌿', 'sun': '☀️', 'moon': '🌙', 'star': '⭐', 'sky': '🌤️',
    'cloud': '☁️', 'rain': '🌧️', 'snow': '❄️', 'wind': '🌬️', 'river': '🏞️', 'lake': '🏞️', 'mountain': '⛰️', 'sea': '🌊',
    'nature': '🌿', 'leaf': '🍃', 'rock': '🪨', 'forest': '🌲', 'garden': '🌷', 'bat': '🦇', 'pumpkin': '🎃', 'halloween': '🎃',
    'costume': '🧛', 'monster': '👾', 'christmas': '🎄', 'santa': '🎅', 'easter': '🐣', 'tet': '🧧', 'lantern': '🏮',
    'box': '📦', 'table': '🪑', 'chair': '🪑', 'door': '🚪', 'window': '🪟', 'bag': '🎒', 'lamp': '💡', 'sofa': '🛋️', 'cupboard': '🗄️',
    'on': '⬆️', 'in': '📥', 'under': '⬇️', 'behind': '↩️', 'next to': '↔️', 'between': '↔️', 'in front of': '⏩',
    'menu': '📋', 'food': '🍽️', 'rice': '🍚', 'noodles': '🍜', 'soup': '🍲', 'bread': '🍞', 'apple': '🍎', 'banana': '🍌',
    'orange': '🍊', 'pear': '🍐', 'grapes': '🍇', 'watermelon': '🍉', 'pineapple': '🍍', 'juice': '🧃', 'water': '💧', 'tea': '🍵',
    'ice cream': '🍦', 'chips': '🍟', 'burger': '🍔', 'pizza': '🍕', 'sausage': '🌭', 'chocolate': '🍫', 'money': '💵', 'waiter': '🤵',
    'hungry': '😋', 'thirsty': '🥤', 'happy': '😀', 'sad': '😢', 'tired': '😴', 'angry': '😠', 'scared': '😨',
    'friend': '🤝', 'family': '👨‍👩‍👧', 'mother': '👩', 'father': '👨', 'baby': '👶', 'kid': '🧒', 'boy': '👦', 'girl': '👧',
    'start': '🏁', 'end': '🏁', 'find': '🔍', 'look': '👀', 'listen': '👂', 'enjoy': '😊', 'understand': '💡', 'well done': '👏',
}


def emo(en):
    k = en.lower().strip(' .!?')
    if k in EMO:
        return EMO[k]
    for w in re.findall(r"[a-z']+", k):
        if w in EMO:
            return EMO[w]
        if w.endswith('s') and w[:-1] in EMO:
            return EMO[w[:-1]]
    return ''


def card(en, zh, lab=''):
    """thẻ en/zh: lấy tranh, giọng cũ nếu trùng chữ; chưa có thì tranh lô mới / biểu tượng."""
    en = (en or '').strip()
    zh = (zh or '').strip()
    k = en.lower().rstrip('!.?')
    old = EN_OLD.get(k, (None, None))[1]
    zold = ZH_OLD.get(re.sub(r'[！。？，、\s]', '', zh), (None, None))[1] if zh else None
    img = img_new(en) if en else ''
    if not img and old and old['img'] and has_file(mp(old['img'])):
        img = mp(old['img'])
    if not img and zold and zold['img'] and has_file(mp(zold['img'])) and zold['en'].lower().rstrip('!.?') == k:
        img = mp(zold['img'])
    zh = re.sub(r'[。！？!?.]+$', '', zh) if len(zh) <= 8 else zh
    c = {'en': en, 'zh': zh, 'py': py(zh) if zh else '', 'img': img,
         'a_en': audio('en', en) if en else '', 'a_zh': audio('zh', zh) if zh else ''}
    if not c['a_en'] and old and old['a_en'] and has_file(mp(old['a_en'])):
        c['a_en'] = mp(old['a_en'])
    if zh and not c['a_zh'] and zold and zold['a_zh'] and has_file(mp(zold['a_zh'])):
        c['a_zh'] = mp(zold['a_zh'])
    if not img:
        c['e'] = emo(en) or '🌳'
    if lab:
        c['lab'] = lab
    return c


# ---------------------------------------------------------------- tách khung
BR = re.compile(r'\[[^\]]*\]')
LABEL = re.compile(r'^\s*([^:：]{1,60})[:：]\s*')


def label_kind(lab):
    l = lab.lower()
    if 'nghe' in l:
        return 'nghe'      # nghe hiểu / nghe làm quen: có tranh, không kiểm tra
    if l.startswith('mới'):
        return 'moi'
    if l.startswith('ôn'):
        return 'on'
    return 'khac'


def split_segs(s):
    out = []
    for seg in [x for p in s.split('|') for x in re.split(r'\s+·\s+(?=(?:Mới|Ôn|Nghe)[^:：]{0,50}[:：])', p)]:
        m = LABEL.match(seg)
        lab = m.group(1).strip() if m and not HAN.search(m.group(1)) else ''
        body = seg[m.end():] if lab else seg
        out.append((lab, body))
    return out


def tu_en(s):
    out = []
    for lab, body in split_segs(s):
        body = BR.sub('', body)
        for w in re.split(r',(?![^()]*\))', body):
            w = re.sub(r'\([^)]*\)', '', w).strip(' .;')
            w = re.sub(r'\s+', ' ', w)
            if not w or VI_CH.search(w) or HAN.search(w):
                continue
            for x in w.split('/'):
                x = x.strip()
                if x:
                    out.append((label_kind(lab), x))
    return out


def tu_zh(s):
    out = []
    for lab, body in split_segs(s):
        for w in re.split(r'[,，/、](?![^()（）]*[)）])', BR.sub('', body)):
            h = ''.join(re.findall(r'[一-鿿]+', re.sub(r'\([^)]*\)', '', w)))
            g = re.search(r'\(=\s*([^)]*)\)', w)
            gl = g.group(1).split(';')[0].strip() if g else ''
            if h:
                out.append((label_kind(lab), h, gl))
    return out


def cum_list(s, lang):
    out = []
    for lab, body in split_segs(s):
        kind = label_kind(lab) if lab else 'moi'
        body = BR.sub('', body)
        for p in body.split(' / '):
            p = p.strip()
            if not p:
                continue
            if lang == 'en':
                for q in p.split('='):
                    q = re.sub(r'\([^)]*\)', '', q).strip(' .;')
                    if q and re.search('[A-Za-z]', q) and not VI_CH.search(q) and not HAN.search(q):
                        out.append((kind, q, ''))
            else:
                g = re.search(r'\(=\s*([^)]*)\)', p)
                h = ''.join(re.findall(r'[一-鿿，、…]+|Bông|Leo|Anna|Xiaomei|Vũ', re.sub(r'\([^)]*\)', '', p.split('(')[0])))
                if HAN.search(h):
                    out.append((kind, h, g.group(1).strip() if g else ''))
    return out


EXAM = re.compile(r'Starters|YCT|Đề luyện|Phiên dịch nhí|Chuyển ngữ|Lỗi hay gặp|Example|Question|Box:')


def protect(s):   # giữ " / " bên trong [ ] không bị tách
    return re.sub(r'\[[^\]]*\]', lambda m: m.group(0).replace(' / ', ' ∕ '), s)


def cau_en(s):
    plain, exam = [], []
    mode = None
    for p in protect(s).split(' / '):
        tags = re.findall(r'\[([^\]]*)\]', p)
        for t in tags:
            if EXAM.search(t):
                mode = t
            elif t.startswith('Ngữ pháp') or t.startswith('Lời'):
                mode = mode if mode and 'Đọc' in mode else None
        q = BR.sub('', p).strip()
        q = re.split(r'\s+[–-]\s+con\s', q)[0]
        q = re.sub(r'^\s*(Mới|Ôn)\s*[:：]\s*', '', q).strip()
        q = re.sub(r'\([^)]*\)', '', q)
        q = re.sub(r'\s+', ' ', q).strip(' ;')
        if not q or VI_CH.search(q) or HAN.search(q) or not re.search('[A-Za-z]', q) or re.search(r'→|PS-\d|___|\d\)', q):
            continue
        if mode:
            exam.append((mode, q))
        else:
            plain.append(q)
    return plain, exam


ZH_SENT = re.compile(r'([^()（）=]*?[一-鿿][^()（）]*?[。！？!?])')


def cau_zh(s):
    """→ (bridge, plain[(zh, gloss_en)], exam[(tag, zh)])"""
    bridge, plain, exam = None, [], []
    mode = None
    for p in protect(s).split(' / '):
        tags = re.findall(r'\[([^\]]*)\]', p)
        if any(t.startswith('Cầu nối') for t in tags) and '↔' in p:
            m = re.match(r'\s*\[Cầu nối[^\]]*\]\s*(.*?)\s*↔\s*([^()（]+)', p)
            note = re.findall(r'\[(giống[^\]]*)\]', p)
            if m:
                bridge = {'en': m.group(1).strip(), 'zh': m.group(2).strip(), 'note': note[0] if note else ''}
            continue
        for t in tags:
            if EXAM.search(t):
                mode = t
        if any('Phiên dịch' in t or 'Chuyển ngữ' in t for t in tags):
            continue
        body = BR.sub('', p)
        g = re.search(r'\(=\s*([^)]*)\)', body)
        gl = g.group(1).strip() if g else ''
        body = re.sub(r'\((?:[^()]*[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ][^()]*)\)', '', body)
        body = re.sub(r'（[^）]*）', '', body).strip()
        body = re.sub(r'^\s*(Mới|Ôn)\s*[:：]\s*', '', body)
        if not HAN.search(body) or VI_CH.search(re.sub(r'Bông|Vũ', '', body)) or re.search(r'→|PS-\d|___|\d\)', body):
            continue
        body = re.sub(r'\s+', '', body) if not re.search('[A-Za-z]', body) else body.strip()
        if mode:
            exam.append((mode, body))
        else:
            plain.append((body, gl))
    return bridge, plain, exam


SPEAK = {'bông': 'bong', 'leo': 'leo', 'anna': 'anna', 'xiaomei': 'xiaomei', 'vũ': 'nhan', 'mom': 'me_bong', 'mum': 'me_bong',
         'mummy': 'me_bong', 'mommy': 'me_bong', '妈妈': 'me_bong', 'dad': 'bo_bong', 'daddy': 'bo_bong', '爸爸': 'bo_bong',
         'grandpa': 'ong', '爷爷': 'ong', 'grandma': 'ba', '奶奶': 'ba', 'teacher': 'nam', 'mr nam': 'nam', 'nam老师': 'nam',
         '老师': 'nam', 'mrs lan': 'lan', 'lan老师': 'lan', 'kids': 'kids', 'class': 'kids', '小朋友们': 'kids', '同学们': 'kids'}
NAME_RE = r'(Bông|Leo|Anna|Xiaomei|Vũ|Mom|Mum|Mummy|Mommy|Dad|Daddy|Grandpa|Grandma|Teacher|Mr Nam|Mrs Lan|Kids|Class|妈妈|爸爸|爷爷|奶奶|Nam老师|Lan老师|老师|小朋友们|同学们)'


def story(s, lang):
    """→ (title, [(who, text)])"""
    s = BR.sub('', s).strip()
    if lang == 'zh':
        s = re.sub(r'[（(](?:[^()（）]*[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ][^()（）]*)[)）]\s*$', '', s).strip()
    title, _, body = s.partition(' — ')
    if not body:
        title, body = '', s
    lines = []
    parts = re.split(NAME_RE + r'\s*[:：]', body)
    if len(parts) > 1:
        pre = parts[0].strip()
        if pre:
            lines += [('narr', x) for x in sentences(pre, lang)]
        for i in range(1, len(parts) - 1, 2):
            who = SPEAK.get(parts[i].lower(), SPEAK.get(parts[i], 'narr'))
            txt = parts[i + 1].strip()
            if txt:
                lines.append((who, txt))
    else:
        lines = [('narr', x) for x in sentences(body, lang)]
    return title.strip(), lines


def sentences(t, lang):
    if lang == 'zh':
        xs = re.findall(r'[^。！？]*[。！？][”"]?', t)
        rest = re.sub(r'.*[。！？][”"]?', '', t)
        xs = [x.strip() for x in xs if x.strip()]
        if rest.strip():
            xs.append(rest.strip())
    else:
        xs = [x.strip() for x in re.split(r'(?:(?<=[.!?])|(?<=[.!?]["”]))\s+(?=[A-Z"“])', t) if x.strip()]
    # gộp câu ngắn để mỗi trang truyện 1–2 câu
    out, buf = [], ''
    for x in xs:
        if buf and len(buf) + len(x) < (40 if lang == 'zh' else 90):
            buf += (' ' if lang == 'en' else '') + x
        else:
            if buf:
                out.append(buf)
            buf = x
    if buf:
        out.append(buf)
    return out


# ---------------------------------------------------------------- bản đồ, đơn vị
UNITS = {1: ('Time & Date 1', '时间和日期（一）'), 2: ('Time & Date 2', '时间和日期（二）'), 3: ('My day', '我的一天'),
         4: ('Hobby', '爱好'), 5: ('Places', '地方'), 6: ('Jobs', '职业'), 7: ('Transport', '交通'), 8: ('Zoo', '动物园'),
         9: ('Farm', '农场'), 10: ('Nature', '大自然'), 11: ('Where things are', '东西在哪儿'), 12: ('Restaurant', '饭店')}
T_ = 'tai-nguyen/trang/'
UNIT_BG = {1: T_ + 'ls_class.webp', 2: T_ + 'ls_banner_v2_the.webp', 3: T_ + 'ls_home.webp', 4: T_ + 'ls_o_truyen_v3.webp',
           5: T_ + 'cn_banner_v1.webp', 6: T_ + 'cn_banner_v2.webp', 7: T_ + 'cn_banner_v3.webp', 8: T_ + 'ls_park.webp',
           9: T_ + 'ban_do_seed_3.webp', 10: T_ + 'ls_park.webp', 11: T_ + 'ls_home.webp', 12: T_ + 'ls_school.webp'}


def block_of(n):
    if n <= 4:
        return ('mo', 'Mở khoá · ôn Seedling', 0)
    if n <= 36:
        return ('u', '', (n - 5) // 8 + 1)
    if n <= 40:
        return ('on1', 'Ôn chặng 1', 0)
    if n <= 72:
        return ('u', '', (n - 41) // 8 + 5)
    if n <= 76:
        return ('on2', 'Ôn chặng 2', 0)
    if n <= 108:
        return ('u', '', (n - 77) // 8 + 9)
    if n <= 112:
        return ('cuoi', 'Cuối khoá', 0)
    return ('le', 'Lễ hội', 0)


# ---------------------------------------------------------------- từ điển Anh – Trung để ghép câu, cụm
import jieba   # noqa: E402
DICT, RDICT = collections.defaultdict(set), collections.defaultdict(set)


def _add(e, z):
    e = re.sub(r'\s+', ' ', e.lower().strip(' .!?')); z = re.sub(r'[！。？，、\s]', '', z)
    if e and z and len(z) <= 6 and len(e.split()) <= 4:
        DICT[e].add(z); RDICT[z].add(e)


for _n, (_r, _w) in WEB.items():
    for _k, _h, _gl in tu_zh(_w['zh'].get('tu', '')):
        for _g in re.split(r'[,/;]| or ', _gl):
            _add(_g, _h)
    for _k, _h, _gl in cum_list(_w['zh'].get('cum', ''), 'zh'):
        if _gl:
            _add(_gl, _h)
for _c in OLD['cards']:
    if _c['zh'] and not re.search(r'[A-Za-z]', _c['zh']):
        _add(_c['en'], _c['zh'])
for _e, _z in [('i', '我'), ('you', '你'), ('he', '他'), ('she', '她'), ('we', '我们'), ('they', '他们'), ('my', '我的'),
               ('your', '你的'), ('today', '今天'), ('what', '什么'), ('where', '哪儿'), ('who', '谁'), ('like', '喜欢'),
               ('go', '去'), ('not', '不'), ('look', '看'), ('have got', '有'), ("i've got", '我有'), ('there is', '有'),
               ('there are', '有'), ('is', '是'), ('am', '是'), ('are', '是'), ('and', '和'), ('in', '里'), ('on', '上')]:
    DICT[_e].add(_z); RDICT[_z].add(_e)
FUNC = {'i', 'you', 'he', 'she', 'it', 'we', 'they', 'is', 'am', 'are', 'a', 'an', 'the', 'to', 'and', 'in', 'on', 'at', 'my',
        'your', 'not', 'what', 'this', 'that', 'there is', 'there are', 'look', 'go', 'have got', 'like', 'of', 'with'}
ZH_PART = set('的了吧呢吗啊呀很也都就')
NAMES = re.compile(r'Bông|Leo|Anna|Xiaomei|Vũ|Ben|Sue|Nam|\d+')


def en_grams(s):
    ws = re.findall(r"[a-z']+", s.lower())
    out = set()
    for k in (3, 2, 1):
        for i in range(len(ws) - k + 1):
            g = ' '.join(ws[i:i + k])
            if g in DICT:
                out.add(g)
            elif k == 1 and g.endswith('s') and g[:-1] in DICT:
                out.add(g[:-1])
    return out


def strict_len_ok(e, z):
    return not re.search(r'[.!?。！？]', e + z)


def match_score(e, z):
    """điểm khớp nghĩa hai chiều; None nếu chắc chắn không khớp"""
    if set(NAMES.findall(e)) != set(NAMES.findall(z)):
        return None
    if ('?' in e) != bool(re.search(r'[？?]', z)):
        return None
    if len(re.findall(r'[.!?](?=\s|$)', e.strip())) != len(re.findall(r'[。！？!?]', z)) and not strict_len_ok(e, z):
        return None
    zc = re.sub(r'[A-Za-zÀ-ỹ\s]', '', z)
    eg = en_grams(e)
    cont = [g for g in eg if g not in FUNC]
    hit = [g for g in cont if any(v in zc for v in DICT[g])]
    toks = [t for t in jieba.lcut(re.sub(r'[^一-鿿]', '', zc)) if t in RDICT]
    el = ' ' + ' '.join(re.findall(r"[a-z']+", e.lower())) + ' '
    zcont = [t for t in toks if not (RDICT[t] <= FUNC)]
    zhit = [t for t in zcont if any((' ' + x + ' ') in el or (' ' + x + 's ') in el for x in RDICT[t])]
    if not hit and not zhit:
        return None
    unk = [w for w in re.findall(r"[a-z']+", e.lower()) if len(w) > 2 and w not in FUNC and not any(w in g.split() for g in eg)
           and w.rstrip('s') not in DICT and w not in ('says', 'goes', 'does', 'has', 'can', 'too', 'also', 'very', 'so', 'please')]
    r1 = len(hit) / (len(cont) + .5 * len(unk)) if cont else 1
    r2 = len(zhit) / len(zcont) if zcont else 1
    return r1, r2, len(hit) + len(zhit)


def strict_ok(e, z):
    """cụm: mọi từ tiếng Anh có nghĩa phải có trong tiếng Trung và mọi từ tiếng Trung phải có trong tiếng Anh"""
    if set(NAMES.findall(e)) != set(NAMES.findall(z)):
        return False
    zc = re.sub(r'[^一-鿿]', '', z)
    eg = en_grams(e)
    ws = [w for w in re.findall(r"[a-z']+", e.lower()) if w not in ('a', 'an', 'the', 'to', 'at', 'in', 'on', 'of')]
    for w in ws:
        if not any(w in g.split() and any(v in zc for v in DICT[g]) for g in eg) and not (w.endswith('s') and w[:-1] in DICT and any(v in zc for v in DICT[w[:-1]])):
            return False
    el = ' ' + ' '.join(re.findall(r"[a-z']+", e.lower())) + ' '
    for t in jieba.lcut(zc):
        if all(ch in ZH_PART for ch in t):
            continue
        if t not in RDICT or not any((' ' + x + ' ') in el or (' ' + x + 's ') in el for x in RDICT[t]):
            return False
    return True


def pair_up(ens, zhs, strict):
    """ghép tham lam theo điểm; strict (cụm): mọi từ có nghĩa phải khớp hai chiều"""
    cand = []
    for i, e in enumerate(ens):
        for j, z in enumerate(zhs):
            if strict:
                if strict_ok(e, z):
                    cand.append((len(e), i, j))
                continue
            sc = match_score(e, z)
            if not sc:
                continue
            r1, r2, k = sc
            ok = (r1 >= .99 and r2 >= .99) if strict else (r1 >= .75 and r2 >= .75 and k >= 2)
            if ok:
                cand.append((r1 + r2 + k * .1, i, j))
    used_i, used_j, out = set(), set(), []
    for _, i, j in sorted(cand, reverse=True):
        if i in used_i or j in used_j:
            continue
        used_i.add(i); used_j.add(j); out.append((ens[i], zhs[j]))
    return out, [e for i, e in enumerate(ens) if i not in used_i], [z for j, z in enumerate(zhs) if j not in used_j]


# ---------------------------------------------------------------- sinh từng ngày
SEEN_EN, SEEN_PAIR = set(), {}          # từ đã gặp (để Gọi lại, Ôn); en → thẻ
NEW_BY_DAY = {}
TYPE_FIRST = {}                         # dạng bài → ngày gặp đầu (lời Việt "Bài mới nhé!")
VI_LINES = 0
days, aumap_used = {}, {}
need_voice = []                         # mục chưa có giọng file (lô đợt 1 sẽ làm)
need_img = set()


def note_au(c):
    for l in ('en', 'zh'):
        t = c.get(l)
        if t and not c.get('a_' + l):
            need_voice.append((l, t))
    if not c.get('img') and c.get('en'):
        need_img.add(c['en'])


def pick(xs, n, seed):
    """chọn n mục, ưu tiên mục mới gần đây, xoay vòng theo ngày để không lặp y hệt"""
    xs = list(xs)[-24:]
    if len(xs) <= n:
        return xs
    start = (seed * 5) % len(xs)
    return (xs[start:] + xs[:start])[:n]


for n in range(1, 121):
    r, w = WEB[n]
    kind, bname, unit = block_of(n)
    E, Z = w['en'], w['zh']
    label = re.sub(r'^Ngày \d+\.\s*', '', w['label'])

    # ---- từ: ghép Anh – Trung theo (= …) của khung
    ens = tu_en(E.get('tu', ''))
    zhs = tu_zh(Z.get('tu', ''))
    zh_by_en = {}
    for k, h, gl in zhs:
        for g in re.split(r'[,/;]| or ', gl):
            g = g.strip().lower()
            if g:
                zh_by_en.setdefault(g, (k, h))
    new_cards, rev_cards, nghe_cards = [], [], []
    used_zh = set()
    for k, x in ens:
        z = zh_by_en.get(x.lower())
        zz = z[1] if z else ''
        if not zz:
            day_zh = set(h for _, h, _ in zhs)
            cand = [v for v in DICT.get(x.lower(), ()) if v in day_zh]
            if len(cand) == 1:
                zz = cand[0]
        if not zz and x.lower() in SEEN_PAIR:
            zz = SEEN_PAIR[x.lower()]['zh']
        if not zz:
            o = EN_OLD.get(x.lower().rstrip('!.?'), (None, None))[1]
            if o and o['zh'] and len(o['zh']) <= 6:
                zz = o['zh']
        if zz:
            used_zh.add(zz)
        c = card(x, zz)
        (new_cards if k == 'moi' else nghe_cards if k == 'nghe' else rev_cards).append(c)
    # chữ Trung chưa ghép được (khung không có (= …)) → thẻ chỉ có nghĩa Anh trong ngoặc
    for k, h, gl in zhs:
        if h in used_zh or k != 'moi':
            continue
        en_g = gl.split(';')[0].split(',')[0].strip()
        c = card(en_g or '', h)
        if not en_g:
            c['en'] = ''
        new_cards.append(c)
        used_zh.add(h)

    # ---- cụm
    cen = cum_list(E.get('cum', ''), 'en')
    czh = cum_list(Z.get('cum', ''), 'zh')
    cum_pairs = []
    zg = {gl.lower(): h for _, h, gl in czh if gl}
    for _, q, _ in cen:
        if q.lower() in zg:
            cum_pairs.append((q, zg[q.lower()]))
    got = set(a for a, _ in cum_pairs) | set(b for _, b in cum_pairs)
    m2, cum_en_solo, cum_zh_solo = pair_up([q for _, q, _ in cen if q not in got], [h for _, h, _ in czh if h not in got], True)
    cum_pairs += m2

    # ---- câu
    pen, xen = cau_en(E.get('cau', ''))
    bridge, pzh, xzh = cau_zh(Z.get('cau', ''))
    pairs = []
    gl_map = {gl.rstrip('.!?').lower(): z for z, gl in pzh if gl}
    left_en = []
    for s in pen:
        z = gl_map.get(s.rstrip('.!?').lower())
        if z:
            pairs.append((s, z))
        else:
            left_en.append(s)
    left_zh = [z for z, gl in pzh if not gl]
    m2, solo_en, solo_zh = pair_up(left_en, left_zh, False)
    pairs += m2
    if bridge and not any(b == bridge['en'] for b, _ in pairs):
        pairs.insert(0, (bridge['en'], bridge['zh'].rstrip()))

    # ---- truyện
    t_en, l_en = story(E.get('truyen', ''), 'en')
    t_zh, l_zh = story(Z.get('truyen', ''), 'zh')

    hero = UNIT_BG.get(unit, T_ + 'ls_school.webp')
    steps = []

    # 1. Ôn nhanh (thẻ Ôn có cả Anh – Trung)
    rv = [c for c in rev_cards if c['zh'] and c['en']][:8]
    if len(rv) >= 3:
        for c in rv:
            c['on'] = True
        steps.append({'type': 'nen', 'cards': rv})
    # 2. Thẻ từ mới (+ cụm mới)
    tc = [c for c in new_cards if c['en'] or c['zh']]
    tc += [dict(card(a, b), plus=True) for a, b in cum_pairs[:4]]
    tc += [dict(c, nghe=True) for c in nghe_cards[:3]]
    seen_k, tc2 = set(), []
    for c in tc:
        k = (c['en'].lower(), c['zh'])
        if k in seen_k or (c['en'] and any(c['en'].lower() == x[0] for x in seen_k)) or (c['zh'] and any(c['zh'] == x[1] for x in seen_k)):
            continue
        seen_k.add(k); tc2.append(c)
    tc = tc2
    if tc:
        steps.append({'type': 'the', 'cards': tc[:12]})
    # 3. Nghe truyện
    if l_en and l_zh:
        if len(l_en) == len(l_zh):
            sc = []
            for (we, te), (wz, tz) in zip(l_en, l_zh):
                sc.append({'who': we if we != 'narr' else wz, 'img': hero, 'en': te, 'zh': tz, 'py': py(tz, True),
                           'a_en': audio('en', te), 'a_zh': audio('zh', tz)})
            steps.append({'type': 'truyen', 'title': t_en, 'title_zh': t_zh, 'scenes': sc})
        else:
            se = [{'who': we, 'img': hero, 'en': te, 'zh': '', 'py': '', 'a_en': audio('en', te), 'a_zh': ''} for we, te in l_en]
            sz = [{'who': wz, 'img': hero, 'en': '', 'zh': tz, 'py': py(tz, True), 'a_en': '', 'a_zh': audio('zh', tz)} for wz, tz in l_zh]
            steps.append({'type': 'truyen', 'title': t_en, 'title_zh': t_zh, 'scenes_en': se, 'scenes_zh': sz})
    # 4. Cầu nối của thầy Nam (tiếng Việt: 1 câu mỗi ngày, chỉ chỗ khó)
    if bridge:
        steps.append({'type': 'cn', 'en': bridge['en'], 'zh': bridge['zh'], 'py': py(bridge['zh'], True),
                      'a_en': audio('en', bridge['en']), 'a_zh': audio('zh', bridge['zh']),
                      'note': bridge['note'], 'vi': CAUNOI_VI.get(n, ''), 'a_vi': ''})
    # 5. Phiên dịch nhí
    pi = [{'en': a, 'zh': b, 'py': py(b, True), 'a_en': audio('en', a), 'a_zh': audio('zh', b)} for a, b in pairs if a and b]
    if len(pi) >= 2:
        steps.append({'type': 'pdn', 'model_first': kind == 'u' and (n - 5) % 8 < 2 or n <= 2, 'items': pi[:6]})
    # 6. Vận động: Anh hay Trung? · cùng nghĩa không?
    allc = [c for c in new_cards + rev_cards if c['en'] and c['zh']]
    qs = []
    for i, c in enumerate(allc[:6]):
        if i % 2 == 0:
            l = 'en' if (n + i) % 4 < 2 else 'zh'
            qs.append({'m': 'aht', 'say': {'t': c[l], 'l': l, 'a': c['a_' + l]}, 'ans': 0 if l == 'en' else 1})
        else:
            other = allc[(i + 3) % len(allc)] if len(allc) > 3 else None
            same = (n + i) % 3 != 0 or not other or other['zh'] == c['zh']
            z = c if same else other
            qs.append({'m': 'ds', 'card': {'img': c['img'], 'e': c.get('e', ''), 'en': c['en']},
                       'say': {'t': z['zh'], 'l': 'zh', 'a': z['a_zh']}, 'ans': 0 if same else 1})
    if len(qs) >= 3:
        steps.append({'type': 'game', 'qs': qs})
    # 7. Nói theo (câu của ngày, Anh rồi Trung)
    turns = []
    for it in pi[:3]:
        turns.append({'img': hero, 'say': [{'t': it['en'], 'l': 'en', 'w': 'nam', 'a': it['a_en']}]})
        turns.append({'img': hero, 'say': [{'t': it['zh'], 'l': 'zh', 'w': 'nam', 'a': it['a_zh']}]})
    if turns:
        steps.append({'type': 'noi', 'turns': turns})
    # 8. Ai nói câu này? (truyện có lời thoại)
    sp = [x for x in (l_en or []) if x[0] not in ('narr',)]
    whos = sorted(set(x[0] for x in sp))
    if len(whos) >= 2 and len(sp) >= 3:
        qs = []
        for i, (wh, te) in enumerate(sp[:5]):
            qs.append({'say': {'t': te, 'l': 'en', 'a': audio('en', te)}, 'ans': wh})
        steps.append({'type': 'cham', 'opts': whos[:3] if len(whos) <= 3 else whos[:3], 'qs': [q for q in qs if q['ans'] in whos[:3]]})
        if len(steps[-1]['qs']) < 2:
            steps.pop()
    # 9. YCT 听后回答: câu hỏi – đáp trong phần tiếng Trung
    tl = []
    for z, gl in pzh + [(x[1], '') for x in xzh]:
        m = re.match(r'^(.*?[？?])\s*[–—-]?\s*(.+[。！!.])$', z)
        if m and HAN.search(m.group(2)):
            q, a = m.group(1).strip(), m.group(2).strip(' –—-')
            if re.match(r'^(女|男)[：:]', q):
                continue
            tl.append({'q': q, 'py': py(q, True), 'a': a, 'apy': py(a, True), 'a_q': audio('zh', q), 'a_a': audio('zh', a)})
    if tl:
        steps.append({'type': 'tl', 'items': tl[:5]})
    # 10. Dạng đề nghe: đúng / sai với tranh (ngày luyện đề)
    exam_day = bool(re.search(r'Luyện đề|Đề luyện|Đề thi|Thi thử|thi thử', w['label']))
    if exam_day:
        pool = [c for c in SEEN_PAIR.values() if c['img']] + [c for c in new_cards + rev_cards if c['img'] and c['zh']]
        dq = []
        for i, c in enumerate(pool[-10:][:5]):
            other = pool[(i * 3 + n) % len(pool)]
            tf = (i + n) % 2 == 0 or other['en'] == c['en']
            l = 'en' if i % 2 == 0 else 'zh'
            show = c if tf else other
            dq.append({'say': {'t': c[l], 'l': l, 'a': c['a_' + l]}, 'py': c['py'] if l == 'zh' else '', 'tf': True,
                       'ans': 0 if tf else 1, 'opts': ['✓', '✗'], 'img': show['img'], 'desc': show['en']})
        if len(dq) >= 3:
            steps.append({'type': 'de', 'qs': dq})
    # 11. Gọi lại (ngày ôn): từ mới các ngày trước, có tranh
    if kind != 'u' or (n - 5) % 8 in (3, 7):
        old = [c for c in SEEN_PAIR.values() if c['zh'] and c['en']]
        gc = pick(old, 5, n)
        if len(gc) >= 3:
            steps.append({'type': 'goi', 'from': 'các ngày trước', 'cards': gc})

    for c in new_cards:
        if c['en'] and c['zh']:
            SEEN_PAIR[c['en'].lower()] = c
    NEW_BY_DAY[n] = [c['en'] or c['zh'] for c in new_cards]
    for s in steps:
        TYPE_FIRST.setdefault(s['type'], n)
        for c in s.get('cards', []):
            note_au(c)

    vids = []
    for l in ('en', 'zh'):
        v = (E if l == 'en' else Z).get('video', '')
        m = re.search(r'(https://www\.youtube\.com/watch\?v=[\w-]+)', v)
        if m:
            t = v.split(' – ')[0].strip()
            vids.append({'l': l, 't': t, 'url': m.group(1)})

    unitname = UNITS[unit][0] if unit else bname
    days[n] = {'n': n, 'unit': str(unit) if unit else 'Ôn', 'unitname': unitname, 'kind': 'Phần' if unit else 'Ôn',
               'part': (f'Ngày {(n - 5) % 8 + 1}/8' if unit else bname), 'week': (n - 1) // 4 + 1, 'before': r['buoi'], 't': label, 'story': t_en,
               'hero': hero, 'goal': label, 'bg': [], 'video': vids, 'block': kind, 'steps': steps}

# ---------------------------------------------------------------- bản đồ
MAP = []
MAP.append({'key': 'mo', 'name': 'Mở khoá', 'topic': 'Ôn Seedling · 复习', 'story': 'Hello, Canopy!', 'chang': 1, 'unit': 'Ôn',
            'img': T_ + 'the_gioi_canopy.webp', 'items': [['day', d] for d in range(1, 5)]})
for u in range(1, 13):
    s = 5 + (u - 1) * 8 + (0 if u <= 4 else 4 if u <= 8 else 8)
    ch = 1 if u <= 4 else 2 if u <= 8 else 3
    MAP.append({'key': f'u{u}', 'name': f'Unit {u}', 'topic': f'{UNITS[u][0]} · {UNITS[u][1]}', 'story': days[s]['story'] or UNITS[u][0],
                'chang': ch, 'unit': str(u), 'img': UNIT_BG[u], 'items': [['day', d] for d in range(s, s + 8)]})
    if u == 4:
        MAP.append({'key': 'on1', 'name': 'Ôn chặng 1', 'topic': 'Unit 1–4 · 复习', 'story': '', 'chang': 1, 'unit': 'Ôn', 'img': T_ + 'ls_school.webp', 'items': [['day', d] for d in range(37, 41)]})
    if u == 8:
        MAP.append({'key': 'on2', 'name': 'Ôn chặng 2', 'topic': 'Unit 5–8 · 复习', 'story': '', 'chang': 2, 'unit': 'Ôn', 'img': T_ + 'ls_school.webp', 'items': [['day', d] for d in range(73, 77)]})
MAP.append({'key': 'cuoi', 'name': 'Cuối khoá', 'topic': 'Ôn toàn khoá · Starters · YCT2', 'story': '', 'chang': 3, 'unit': 'Ôn', 'img': T_ + 'ls_school.webp', 'items': [['day', d] for d in range(109, 113)]})
MAP.append({'key': 'le', 'name': 'Lễ hội', 'topic': 'Festivals · 节日 (nghe hiểu)', 'story': '', 'chang': 3, 'unit': 'Ôn', 'img': T_ + 'ls_park.webp', 'items': [['day', d] for d in range(113, 121)]})

UNITS_Q = [{'u': u, 'n': f'Unit {u} · {UNITS[u][0]}', 'days': list(range(5 + (u - 1) * 8 + (0 if u <= 4 else 4 if u <= 8 else 8),
                                                                   13 + (u - 1) * 8 + (0 if u <= 4 else 4 if u <= 8 else 8))), 'img': UNIT_BG[u]} for u in range(1, 13)]

# ---------------------------------------------------------------- lời thầy Nam
L = {k: [x for x in LT[k]] for k in LT if isinstance(LT[k], list)}
pairs = lambda ids: [[i, e, z] for grp in L.values() for i, e, z in grp if i in ids]
NAM = {
    # phản hồi: cặp Anh – Trung (xoay vòng)
    'ok': pairs(['d01', 'd02', 'd03', 'd04', 'd05']), 'ok2': pairs(['k12', 'd03', 'k05']), 'retry': pairs(['k10', 'k14', 'k15']),
    'did': pairs(['k01', 'k02', 'k04', 'k07']), 'speak': pairs(['k11', 'k13', 'k06']), 'speak2': pairs(['k11', 'k15']),
    'sai1': pairs(['s03', 's04']), 'later': pairs(['s08', 's06', 's01']), 'quiet': pairs(['n05']), 'quiet2': pairs(['s08']),
    'next': pairs(['x01']), 'stepdone': pairs(['x02', 'x04']), 'daydone': pairs(['x03']), 'bye': pairs(['x03']),
    'turn': pairs(['n01', 'n08']), 'repeat': pairs(['n02', 'n10']), 'listen': pairs(['b10']), 'touch': pairs(['b03']),
    'nen': pairs(['b02']), 'the': pairs(['b16', 'b02']), 'noi': pairs(['b04']), 'hoi': pairs(['b05']), 'goi': pairs(['b12']),
    'chon': pairs(['b26']), 'c3': pairs(['b26']), 'de': pairs(['b29']), 'lam': pairs(['n03']), 'nhac': pairs(['b25']),
    'pdn': pairs(['b13']), 'pdn_go': pairs(['n01']), 'pdn_ok': pairs(['k10']), 'howzh': pairs(['n09']), 'ans': pairs(['s07']),
    'game': pairs(['b01']), 'gamego': pairs(['n08']), 'aht': pairs(['b01']), 'ds': pairs(['b06']), 'map': pairs(['n08']),
    'gonext': pairs(['n08']), 'cn': pairs(['n03']), 'cham': pairs(['b03']), 'meo': pairs(['n03']), 'loi': pairs(['n03']),
}
NAM = {k: [{'en': e, 'zh': z, 'id': i} for i, e, z in v] for k, v in NAM.items() if v}
NGAY_LINES = {i: (e, z) for i, e, z in L.get('ngay', [])}

# câu Việt (chỉ chỗ khó): dạng bài mới lần đầu (vb*), dạng đề lần đầu (vd*)
VI_TYPE = {'the': 'vb12', 'pdn': 'vb09', 'cham': 'vb01', 'noi': 'vb02', 'tl': 'vb03', 'goi': 'vb08', 'game': 'vb15', 'de': 'vd08', 'cn': ''}

# ---------------------------------------------------------------- âm thanh đã có của các câu thầy / mục
au = {}
for d in days.values():
    for s in d['steps']:
        for c in s.get('cards', []) + s.get('items', []) + s.get('scenes', []) + s.get('scenes_en', []) + s.get('scenes_zh', []):
            for l in ('en', 'zh'):
                if c.get(l) and c.get('a_' + l):
                    au[l + ':' + c[l]] = c['a_' + l]
for k, v in AU_NEW.items():
    if has_file(v):
        au[k] = v
nam_au = {}
for f in (os.path.join(ROOT, 'tai-nguyen', 'cp', 'thay', 'map.json'),):
    if os.path.exists(f):
        nam_au = json.load(open(f))

WHO = {k: [v[0], mp(v[1]) if not v[1].startswith('tai-nguyen') else v[1]] for k, v in OLD['who'].items()}
WHO = {k: [v[0], v[1][len('seedling/'):] if v[1].startswith('seedling/') else v[1]] for k, v in WHO.items()}
WHO['nam'] = ['Mr Nam · Nam老师', 'tai-nguyen/cp/nhan-vat/thay_nam_mat.webp']
WHO['narr'] = ['', 'tai-nguyen/cp/nhan-vat/thay_nam_mat.webp']
WHO.pop('lan', None)

SD = {'course': 'canopy', 'who': WHO, 'days': {str(k): v for k, v in days.items()}, 'lop': {}, 'map': MAP, 'soon': {},
      'vi': {}, 'vi_a': {}, 'vi_t': {}, 'bg': {}, 'reader': {}, 'units_q': UNITS_Q, 'aumap': au, 'vi_tx': {},
      'nam': NAM, 'nam_au': nam_au, 'nam_ngay': NGAY_LINES, 'vi_type': {k: VI_KHAC.get(v, '') for k, v in VI_TYPE.items() if v},
      'type_first': TYPE_FIRST}

out = os.path.join(ROOT, 'canopy-data.js')
with open(out, 'w', encoding='utf8') as f:
    f.write('/* Dữ liệu web Canopy · 120 ngày – sinh từ khung Canopy (cong-cu/build_canopy.py). Đừng sửa tay. */\n')
    f.write('window.SD=' + json.dumps(SD, ensure_ascii=False, separators=(',', ':')) + ';\n')

# báo cáo
cnt = collections.Counter(s['type'] for d in days.values() for s in d['steps'])
nsteps = [len(d['steps']) for d in days.values()]
rep = {'so_ngay': len(days), 'buoc': dict(cnt), 'buoc_moi_ngay_min_max': [min(nsteps), max(nsteps)],
       'ngay_it_buoc': [n for n, d in days.items() if len(d['steps']) < 3],
       'the_chua_co_tranh': len(need_img), 'muc_chua_co_giong': len(set(need_voice))}
json.dump({'chua_tranh': sorted(need_img), 'chua_giong': sorted(set(need_voice))},
          open(os.path.join(ROOT, 'cong-cu', 'con_thieu.json'), 'w'), ensure_ascii=False, indent=0)
print(json.dumps(rep, ensure_ascii=False))

# ---------------------------------------------------------------- dải Xem thêm: video bài hát Anh – Trung của ngày (khung)
XT = {}
last = []
for n in range(1, 121):
    v = [{'k': 'song', 'l': x['l'], 'id': x['url'].split('v=')[1], 't': x['t'], 'c': 'YouTube'} for x in days[n]['video']]
    if v:
        last = v
    if days[n]['block'] == 'u' and not v:
        v = last
    if v:
        XT[str(n)] = v
with open(os.path.join(ROOT, 'xem-them-data.js'), 'w', encoding='utf8') as f:
    f.write('/* Tự sinh bởi cong-cu/build_canopy.py từ cột video của khung Canopy – không sửa tay. */\n')
    f.write('const XT_DATA = ' + json.dumps(XT, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('xem thêm:', len(XT), 'ngày')
