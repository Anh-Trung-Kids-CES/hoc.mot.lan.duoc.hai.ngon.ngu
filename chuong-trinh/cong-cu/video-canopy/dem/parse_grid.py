"""Tách mục đọc (từ, cụm, câu) của 120 ngày web Canopy từ khung canopy-a/b/c."""
import json, re, sys, collections
G=sys.argv[1]
HAN=re.compile(r'[一-鿿]')
def clean_en(s):
    s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
    s=s.replace('–',' - ').strip(' .;,')
    return re.sub(r'\s+',' ',s).strip()
def split_tu_en(s):
    out=[]
    for seg in s.split('|'):
        seg=seg.strip()
        m=re.match(r'^(Mới[^:]*|Ôn[^:]*|Nghe làm quen[^:]*):\s*(.*)$',seg)
        lab,body=(m.group(1),m.group(2)) if m else ('?',seg)
        for w in re.split(r',(?![^()]*\))',body):
            w=clean_en(w)
            if w: out.append((lab,w))
    return out
def split_tu_zh(s):
    out=[]
    for seg in s.split('|'):
        seg=seg.strip()
        m=re.match(r'^(Mới[^:]*|Ôn[^:]*|Nghe làm quen[^:]*):\s*(.*)$',seg)
        lab,body=(m.group(1),m.group(2)) if m else ('?',seg)
        for w in re.split(r'[,，]',body):
            h=''.join(re.findall(r'[一-鿿]+',re.sub(r'\([^)]*\)','',w)))
            if h: out.append((lab,h))
    return out
def split_cum(s):
    s=re.sub(r'^(Mới|Ôn)\s*:\s*','',s.strip())
    out=[]
    for p in s.split('/'):
        p=re.sub(r'^(Mới|Ôn)\s*:\s*','',p.strip())
        out.append(p)
    return out
PY=re.compile(r"(?<![A-Za-z])[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü'’]+(?![A-Za-z])")
def zh_only(s):
    s=PY.sub('',s)
    s=re.sub(r'\([^)]*\)','',s); s=re.sub(r'（[^）]*）','',s); s=re.sub(r'\[[^\]]*\]','',s)
    return re.sub(r'\s+','',s).strip(' /')
def split_cau_en(s):
    s=re.sub(r'^(Mới|Ôn)\s*:\s*','',s)
    out=[]
    for p in re.split(r' / ',s):
        p=re.sub(r'^(Mới|Ôn)\s*:\s*','',p.strip())
        p=re.sub(r'\[[^\]]*\]','',p).strip()
        p=re.sub(r'^\s*Ôn\s*:\s*','',p)
        for q in re.split(r'\s+[–-]\s+(?=[A-Z])',p):  # hỏi – đáp
            q=q.strip()
            q=clean_en(q)
            if q and re.search('[A-Za-z]',q): out.append(q)
    return out
def split_cau_zh(s):
    out=[]
    s=re.sub(r'\[Cầu nối\][^/]*?↔','',s)  # câu cầu nối: giữ phần Trung sau ↔
    for p in re.split(r' / ',s):
        p=re.sub(r'\[[^\]]*\]','',p)
        p=re.sub(r'^\s*(Mới|Ôn)\s*:\s*','',p)
        z=zh_only(p)
        z=re.sub(r'^.*?→','',z).strip('——-–“”" ')
        if HAN.search(z): out.append(z)
    return out
days=[]
for part in 'abc':
    x=json.load(open(f'{G}/out/canopy-{part}.json'))
    for r in x['rows']:
        for w in r['web']:
            d={'ngay':w['ngay'],'unit':r['unit'],'label':w['label'],'en':{},'zh':{}}
            e,z=w['en'],w['zh']
            d['en']['tu']=split_tu_en(e.get('tu',''))
            d['zh']['tu']=split_tu_zh(z.get('tu',''))
            d['en']['cum']=[clean_en(c) for c in split_cum(e.get('cum','')) if clean_en(c)]
            d['zh']['cum']=[zh_only(c) for c in split_cum(z.get('cum','')) if HAN.search(c)]
            d['en']['cau']=split_cau_en(e.get('cau',''))
            d['zh']['cau']=split_cau_zh(z.get('cau',''))
            d['truyen_en']=e.get('truyen',''); d['video']=[e.get('video',''),z.get('video','')]
            days.append(d)
days.sort(key=lambda d:d['ngay'])
json.dump(days,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print('ngày',len(days), 'ngày đầu-cuối',days[0]['ngay'],days[-1]['ngay'])
c=collections.Counter()
for d in days:
    for l in 'en','zh':
        for k in 'tu','cum','cau': c[(l,k)]+=len(d[l][k])
print(c)
