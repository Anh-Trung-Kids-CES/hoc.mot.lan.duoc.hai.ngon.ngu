"""Đợt 1 Canopy: tách sạch từ, cụm, câu của 120 ngày từ khung canopy-a/b/c (nhánh canopy-khung-1412).
Bỏ phần luyện đề Đọc – viết (không cần giọng), bỏ chú thích tiếng Việt, pinyin, ghi chú ngữ pháp.
Giữ câu nghe đề (Starters Nghe, YCT 听后重复) vì con cần nghe."""
import json, re, sys, collections
G = sys.argv[1]
HAN = re.compile(r'[一-鿿]')
VI = re.compile(r'[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]|\b(con|nghe|nói|tranh|cho|bằng|chỗ|trống|điền|xếp|nhóm|câu|đáp|mẫu|phần|từ)\b', re.I)
NAMES_OK = {'Bông', 'Vũ'}
def has_vi(s):
    t = s
    for n in NAMES_OK: t = t.replace(n, '')
    return bool(VI.search(t))
PY = re.compile(r"\((?=[^)]*[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])[^)]*\)|（[^）]*）")
def strip_br(s):
    return re.sub(r'\[[^\]]*\]', '', s)
LAB = re.compile(r'^\s*(Mới[^:：]*|Ôn[^:：]*|Nghe[^:：]*|NL\d*|PS-\d)\s*[:：]\s*')
def segs(s):
    return [x for p in s.split('|') for x in re.split(r'\s+·\s+(?=(?:Mới|Ôn|Nghe))', p)]
SKIP_ZH = {'太了', '得'}
def tu_en(s):
    out = []
    for seg in segs(s):
        m = LAB.match(seg); lab = m.group(1).strip() if m else '?'
        body = seg[m.end():] if m else seg
        for w in re.split(r',(?![^()]*\))|/', re.sub(r'\([^)]*\)', '', strip_br(body))):
            w = w.strip(' .;')
            w = re.sub(r'\s+', ' ', w)
            if w and not has_vi(w): out.append((lab, w))
    return out
def tu_zh(s):
    out = []
    for seg in segs(s):
        m = LAB.match(seg); lab = m.group(1).strip() if m else '?'
        body = seg[m.end():] if m else seg
        for w in re.split(r'[,，]', body):
            h = ''.join(re.findall(r'[一-鿿]+', re.sub(r'\([^)]*\)', '', w)))
            if h and h not in SKIP_ZH: out.append((lab, h))
    return out
def cum(s, l):
    out = []
    for seg in s.split('|'):
        seg = LAB.sub('', seg.strip())
        if re.match(r'^\s*NL\d', seg): continue
        for p in seg.split('/'):
            p = LAB.sub('', p.strip())
            p = re.split(r'\s+[—–-]\s+(?=[A-ZĐ])', p)[0] if l == 'en' else re.split(r'\s+—\s+', p)[0]
            if '↔' in p: continue
            parts = [x.strip() for x in p.split('=')] if '=' in p else [p]
            for q in parts:
                q = strip_br(q)
                if l == 'en':
                    q = re.sub(r'\([^)]*\)', '', q).strip(' .;')
                    q = re.sub(r'\s+', ' ', q)
                    if q and re.search('[A-Za-z]', q) and not has_vi(q) and not HAN.search(q): out.append(q)
                else:
                    q = re.sub(r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü'’ ]+(?=$|/)", '', PY.sub('', q)).strip()
                    q = re.sub(r'\s+', '', q)
                    if HAN.search(q) and not has_vi(q): out.append(q)
    return out
READ_EN = re.compile(r'\[(Starters Đọc|Starters Reading)')
LISTEN_OK = re.compile(r'\[(Starters Nghe|YCT口试|YCT\S* 听)')
DROP_ITEM = re.compile(r'→|___|✓|✗|Example:|Box:|Question \d|^\s*\d\)|[–-]\s*(yes|no)\.?$|\(\d\)|Đáp án')
def prot(s):
    return re.sub(r'\[[^\]]*\]', lambda m: m.group(0).replace(' / ', ' ∕ '), s)
DROP_ZH = re.compile(r'\d\)|___|✓|✗|→\s*$')
def cau_en(s):
    out = []; reading = False
    for p in re.split(r' / ', prot(s)):
        if READ_EN.search(p): reading = True
        if re.search(r'\[(Starters Nghe|Phiên dịch nhí|Ngữ pháp|Chuyển ngữ)', p) and not READ_EN.search(p): reading = False if 'Starters Nghe' in p else reading
        if reading: continue
        p = strip_br(p)
        p = re.split(r'\s+[–-]\s+con\s', p)[0]
        p = re.sub(r'^\s*(Mới|Ôn|PS-\d|NL\d+)\s*[:：]\s*', '', p).strip()
        p = re.sub(r'^\w+ asks in English:\s*', '', p)
        if not p or DROP_ITEM.search(p) or has_vi(p) or HAN.search(p): continue
        for q in re.split(r'\s+[–-]\s+(?=[A-Z"“])', p):
            q = re.sub(r'\s+', ' ', re.sub(r'\([^)]*\)', '', q)).strip(' ;')
            if q and re.search('[A-Za-z]', q): out.append(q)
    return out
READ_ZH = re.compile(r'\[(YCT\d?\s*Đọc|YCT\S*\s*阅读)')
def cau_zh(s):
    out = []; reading = False
    s = re.sub(r'\[Cầu nối\][^↔]*↔', '', s)
    for p in re.split(r' / ', prot(s)):
        if READ_ZH.search(p): reading = True
        elif re.search(r'\[(YCT口试|Ngữ pháp|Chuyển ngữ|Phiên dịch)', p): reading = False
        if reading: continue
        p = strip_br(p)
        p = re.split(r'\s+[–-]\s+con\s', p)[0]
        if '→' in p:
            r = p.split('→', 1)[1]
            if not HAN.search(r): continue
            p = r
        p = PY.sub('', p)
        p = re.sub(r'^\s*(Mới|Ôn|PS-\d|NL\d+)\s*[:：]\s*', '', p)
        p = re.sub(r'^\s*(Xiaomei|Leo|Anna|Bông|Vũ)问：', '', p)
        p = re.sub(r'\[[^\]]*$', '', p)
        p = p.replace('“', '').replace('”', '').strip(' "')
        if not HAN.search(p) or has_vi(p) or DROP_ZH.search(p): continue
        if re.search(r'[A-Za-z]{2,}', re.sub(r'(Anna|Leo|Xiaomei|Bông|Vũ|Puppy|Sue|Tom|Ben|Kim|Lucy|Nam|Lan|Hugo|Eva|Mr|Miss)', '', p)): continue
        if re.search(r'A[一-鿿]+B[一-鿿]+C', p): continue
        p = re.sub(r'(?:^|(?<=[。！？]))\s*(?:Xiaomei|Leo|Anna|Bông|Vũ|老师|妈妈|爸爸|Sue|Ben|问)：', '', p)
        for q in re.split(r'\s*[–-]\s*(?=[一-鿿])', p):
            q = re.sub(r'\s+', '', q).strip()
            if HAN.search(q): out.append(q)
    return out
KEEP = {'Anna','Leo','Xiaomei','Bông','Vũ','Puppy','Sue','Tom','Ben','Kim','Lucy','Nam','Lan','Hugo','Eva','Mr','Miss','Nick','Sam','Grace','May','Alex','Bill','Jill','Dan','Pat','Ann','Matt','Hugo','A','B','C','D','E'}
def zh_clean(q):
    q = re.sub(r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜüÀ-ɏ'’]+", lambda m: m.group(0) if m.group(0) in KEEP else '', q)
    q = re.sub(r'[()（）\[\]]', '', q)
    q = re.sub(r'\s+', '', q).strip(' ,，/')
    return q
def fin_zh(lst): return [y for y in (zh_clean(x) for x in lst) if HAN.search(y)]
days = []
for part in 'abc':
    x = json.load(open(f'{G}/out/canopy-{part}.json'))
    for r in x['rows']:
        for w in r['web']:
            e, z = w['en'], w['zh']
            days.append({'ngay': w['ngay'], 'unit': r['unit'], 'label': w['label'],
                         'en': {'tu': tu_en(e.get('tu', '')), 'cum': cum(e.get('cum', ''), 'en'), 'cau': cau_en(e.get('cau', ''))},
                         'zh': {'tu': tu_zh(z.get('tu', '')), 'cum': fin_zh(cum(z.get('cum', ''), 'zh')), 'cau': fin_zh(cau_zh(z.get('cau', '')))}})
days.sort(key=lambda d: d['ngay'])
json.dump(days, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
c = collections.Counter()
for d in days:
    for l in ('en', 'zh'):
        for k in ('tu', 'cum', 'cau'): c[(l, k)] += len(d[l][k])
print(len(days), c)
