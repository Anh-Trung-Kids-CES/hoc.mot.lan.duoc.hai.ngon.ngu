"""Đọc kết quả nghe kiểm (text) -> danh sách đoạn lệch. Trung: chỉ đánh dấu lỗi khi cả 2 lần nghe cùng lệch chữ hoặc cùng lệch pinyin so với pinyin chuẩn."""
import json, os, sys, re, unicodedata
from gem_common import call, find_key
S = json.load(open('seg_list.json'))['segs']
PY = json.load(open('pinyin_chuan.json')) if os.path.exists('pinyin_chuan.json') else {}
res = {}
for name in sys.argv[1:]:
    r = call('GET', name, timeout=900)
    items = find_key(r, 'inlinedResponses') or []
    while isinstance(items, dict): items = find_key(items, 'inlinedResponses') or []
    for it in items:
        k = it['metadata']['key']; resp = it.get('response') or {}
        try: t = resp['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception: t = ''
        res[k] = t
json.dump(res, open('asr_raw.json', 'w'), ensure_ascii=False, indent=0)
def nz(s): return re.sub(r'[^一-鿿]', '', s.replace('兒', '儿'))
def ne(s): return re.sub(r'[^a-z0-9]', '', s.lower().replace('colour', 'color'))
TONE = {'ā':('a',1),'á':('a',2),'ǎ':('a',3),'à':('a',4),'ē':('e',1),'é':('e',2),'ě':('e',3),'è':('e',4),'ī':('i',1),'í':('i',2),'ǐ':('i',3),'ì':('i',4),
        'ō':('o',1),'ó':('o',2),'ǒ':('o',3),'ò':('o',4),'ū':('u',1),'ú':('u',2),'ǔ':('u',3),'ù':('u',4),'ǖ':('ü',1),'ǘ':('ü',2),'ǚ':('ü',3),'ǜ':('ü',4)}
def syl(s):
    s = unicodedata.normalize('NFC', s.lower())
    out = []
    for w in re.findall(r"[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+", s):
        b = ''.join(TONE.get(c, (c, 0))[0] for c in w); t = max([TONE.get(c, (c, 0))[1] for c in w] + [0])
        out.append((b, t))
    return out
def tone_bad(heard, want):
    W = syl(want); hb = ''.join(b for b, _ in syl(heard))
    if hb != ''.join(b for b, _ in W): return False   # khác chữ: đã có kiểm chữ lo
    H = syl(heard); hs = ''.join(f'{b}{t}' for b, t in H)
    # gióng theo âm tiết của bản chuẩn
    pos = 0; tones = []
    flat = []
    for b, t in H: flat += [(c, t) for c in b]
    for i, (b, t) in enumerate(W):
        seg = flat[pos:pos + len(b)]; pos += len(b)
        ht = max([x[1] for x in seg] + [0])
        if t == 0: continue                      # thanh nhẹ: chấp nhận mọi thanh
        nxt = W[i + 1][1] if i + 1 < len(W) else 0
        if ht == t or ht == 0: continue
        if t == 3 and ht == 2 and nxt == 3: continue   # biến điệu 3+3
        return True
    return False
bad = []
for k, (voice, lang, text) in S.items():
    if lang == 'zh':
        outs = [res.get(f'{k}__{n}', '') for n in (0, 1)]
        if not all(outs): bad.append((k, lang, text, outs, 'thiếu kết quả')); continue
        ch = [nz(o.split('\n')[0]) != nz(text.replace('小美', '小美')) for o in outs]
        want = PY.get(text)
        py = [bool(want) and tone_bad(o.split('\n')[-1], want) for o in outs]
        if all(ch): bad.append((k, lang, text, outs, 'chữ lệch cả 2 lần'))
        elif all(py): bad.append((k, lang, text, outs, 'thanh điệu lệch cả 2 lần'))
        elif any(ch) or any(py): bad.append((k, lang, text, outs, 'nghi: 1 lần lệch'))
    elif lang == 'en':
        o = res.get(f'{k}__0', '')
        if ne(o) != ne(text): bad.append((k, lang, text, [o], 'lệch'))
json.dump(bad, open('asr_bad.json', 'w'), ensure_ascii=False, indent=0)
import collections; print(collections.Counter(b[4] for b in bad), 'tổng đoạn', len(S))
