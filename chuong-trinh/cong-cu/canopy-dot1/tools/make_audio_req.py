"""Tạo yêu cầu lô giọng đợt 1 (không gọi API): mục bài học (despina / zh-cn-techagent-1) + lời thầy Nam (Puck, Anh – Trung – Việt).
Đọc dot1_muc.json (đã áp sửa tiếng Trung), loi_thay_en_zh.json, loi_thay_vi_*.txt. Ghi seg_list.json (đoạn cần đọc) và req/req_aud_XX.json (≤400 yêu cầu/lô)."""
import json, re, hashlib, os, sys
MODEL = sys.argv[1] if len(sys.argv) > 1 else 'gemini-3.8-flash-tts'
def h(*a): return hashlib.md5('|'.join(a).encode()).hexdigest()[:12]
segs = {}   # key -> (voice, lang, text)
def add(voice, lang, text):
    k = f'{lang}_{voice[:4]}_{h(voice, lang, text)}'; segs[k] = (voice, lang, text); return k
plan = {}   # clip id -> list of ('tts', key) | ('ten', path) | ('gap', ms)
for m in json.load(open('dot1_muc.json')):
    if m.get('bo'): continue
    seq = []
    for kind, v in m['seg']:
        if kind == 'ten': seq.append(['ten', v])
        else: seq.append(['tts', add(m['voice'], m['lang'], v)])
    plan[m['id']] = seq
T = json.load(open('loi_thay_en_zh.json'))
for g, rows in T.items():
    if g == 'ghi_chu': continue
    for i, en, zh in rows:
        plan[f'thay_{i}_en'] = [['tts', add('Puck', 'en', en)]]
        plan[f'thay_{i}_zh'] = [['tts', add('Puck', 'zh', zh.replace('Xiaomei', '小美'))]]
for f in ('loi_thay_vi_caunoi.txt', 'loi_thay_vi_khac.txt'):
    for line in open(f):
        if '|' not in line or line.startswith('#'): continue
        i, t = line.rstrip('\n').split('|', 1)
        cid = f'thay_vi_{i}' if not i[0].isdigit() else f'thay_vi_cn{int(i):03d}'
        seq = []
        for part in re.split(r'(\{(?:en|zh):[^}]+\})', t):
            m = re.match(r'\{(en|zh):([^}]+)\}', part)
            if m:
                lang, txt = m.group(1), m.group(2)
                if lang == 'zh': txt = txt.replace('Xiaomei', '小美')
                seq.append(['tts', add('Puck', lang, txt)])
            else:
                p = part.strip()
                if re.fullmatch(r'[\s.,:;!?]*', p): continue
                seq.append(['tts', add('Puck', 'vi', p.lstrip(',;: '))])
        plan[cid] = seq
json.dump({'segs': {k: list(v) for k, v in segs.items()}, 'plan': plan}, open('seg_list.json', 'w'), ensure_ascii=False, indent=0)
os.makedirs('req', exist_ok=True)
for f in os.listdir('req'):
    if f.startswith('req_aud_'): os.remove('req/' + f)
keys = list(segs); n = 0
for i in range(0, len(keys), 400):
    reqs = [{'key': k, 'contents': [{'role': 'user', 'parts': [{'text': segs[k][2]}]}],
             'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': segs[k][0]}}}}}
            for k in keys[i:i + 400]]
    n += 1; json.dump({'model': MODEL, 'display_name': f'canopy-dot1-aud-{n}', 'requests': reqs}, open(f'req/req_aud_{n:02d}.json', 'w'), ensure_ascii=False)
en = sum(len(t) for v, l, t in segs.values() if l == 'en'); zh = sum(len(re.findall(r'[一-鿿]', t)) for v, l, t in segs.values() if l == 'zh')
vi = sum(len(t.split()) for v, l, t in segs.values() if l == 'vi')
sec = len(segs) * 0.4 + en / 5.6 * 0.55 + zh * 0.42 + vi * 0.35
print(f'clip {len(plan)} | đoạn đọc {len(segs)} | lô {n} | ước {sec/60:.0f} phút ≈ {sec*25/1e3:.0f}k token ≈ ${sec*25/1e6*4.5:.2f} batch')
