"""Danh sách clip cần tạo đợt 1 (mục bài học): mỗi mục -> các đoạn (TTS hoặc file tên đã duyệt)."""
import json, re, hashlib, collections
X = json.load(open('items_all.json'))
NAME_CLIP = {('en', 'Xiaomei'): 'seedling/tai-nguyen/giong/en_a348ca9859.mp3',
             ('zh', 'Leo'): 'seedling/tai-nguyen/giong/zh_d837161621.mp3',
             ('zh', 'Anna'): 'seedling/tai-nguyen/giong/zh_279d83ed99.mp3',
             ('zh', 'Bông'): 'seedling/tai-nguyen/giong/zh_fe7a3fbb5b.mp3'}
NEW_NAME = {('zh', 'Sue'), ('zh', 'Ben'), ('zh', 'Vũ')}   # chưa có file tên đã duyệt: tạo mới, chị nghe duyệt
def speak_prep(t, l):
    s = t.replace('“', '').replace('”', '').replace('"', '')
    if l == 'zh':
        s = re.sub(r'(^|(?<=[。！？]))\s*(女|男|A|B|老师|妈妈|爸爸|服务员)：', r'\1', s)
        s = s.replace('Xiaomei', '小美')
    return s.strip()
def segments(t, l):
    s = speak_prep(t, l)
    names = [n for (ll, n) in list(NAME_CLIP) + list(NEW_NAME) if ll == l]
    if not names: return [('tts', s)]
    parts = re.split('(' + '|'.join(map(re.escape, names)) + ')', s)
    out = []
    for p in parts:
        if not p: continue
        if (l, p) in NAME_CLIP: out.append(('ten', NAME_CLIP[(l, p)]))
        elif (l, p) in NEW_NAME: out.append(('ten_moi', p))
        elif re.search(r'[A-Za-z一-鿿0-9]', p): out.append(('tts', p.strip(' ,，')))
    return out
def fid(l, t): return f"{l}_{hashlib.md5((l + ':' + t).encode()).hexdigest()[:10]}"
V = {'en': 'despina', 'zh': 'zh-cn-techagent-1'}
out = []
for x in X:
    if x['src'] == 'kho': continue
    seg = segments(x['text'], x['lang'])
    out.append(dict(id=fid(x['lang'], x['text']), lang=x['lang'], loai=x['loai'], text=x['text'], voice=V[x['lang']],
                    seg=seg, ngay=x['ngay'], src=x['src']))
json.dump(out, open('dot1_muc.json', 'w'), ensure_ascii=False, indent=0)
tts = collections.OrderedDict()
for o in out:
    for k, v in o['seg']:
        if k == 'tts': tts.setdefault((o['lang'], v), 1)
        if k == 'ten_moi': tts.setdefault((o['lang'], v), 1)
c = collections.Counter((o['lang'], o['loai']) for o in out)
print(c); print('mục có ghép tên:', sum(1 for o in out if len(o['seg']) > 1), '| đoạn TTS khác nhau:', len(tts))
print('ký tự EN', sum(len(t) for (l, t) in tts if l == 'en'), '| chữ Hán', sum(len(re.findall(r'[一-鿿]', t)) for (l, t) in tts if l == 'zh'))
for o in out:
    if len(o['seg']) > 1: print(o['text'], o['seg']); break
