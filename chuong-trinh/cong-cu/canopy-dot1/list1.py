import json, re, collections
D=json.load(open('days2.json'))
def nen(s): s=s.lower().replace('’',"'"); return re.sub(r"[^a-z0-9' ]",'',re.sub(r'\s+',' ',s)).strip()
def nzh(s): return re.sub(r'[^一-鿿A-Za-z0-9]','',s)
bank={'en':{},'zh':{}}
for f in ('sd_aumap.json','ls_aumap.json'):
    for k,v in json.load(open(f)).items():
        l,t=k.split(':',1)
        if l in bank: bank[l].setdefault(nen(t) if l=='en' else nzh(t),('sd' if f[0]=='s' else 'ls',v))
for k,v in json.load(open('cn_aumap.json')).items():
    l,t=k.split('|',1)
    if l in bank: bank[l].setdefault(nen(t) if l=='en' else nzh(t),('cn',v))
vm=json.load(open('../repo/chuong-trinh/cong-cu/video-canopy/canopy_video_manifest.json'))
vid={'en':{},'zh':{}}
for v in vm:
    for it in v['items']: vid['en'].setdefault(nen(it['en']),v['ma']); vid['zh'].setdefault(nzh(it['zh']),v['ma'])
out=[]
for l,N in (('en',nen),('zh',nzh)):
    for k in ('tu','cum','cau'):
        seen={}
        for d in D:
            for x in d[l][k]:
                t=x[1] if k=='tu' else x; lab=x[0] if k=='tu' else ''
                n=N(t)
                if not n: continue
                if n in seen: seen[n]['ngay'].append(d['ngay']); continue
                src='kho' if n in bank[l] else ('video' if n in vid[l] else 'moi')
                seen[n]=dict(lang=l,loai=k,text=t,lab=lab,ngay=[d['ngay']],unit=d['unit'],src=src)
        out+=list(seen.values())
json.dump(out,open('items_all.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter((x['lang'],x['loai'],x['src']) for x in out)
for k in sorted(c): print(k,c[k])
