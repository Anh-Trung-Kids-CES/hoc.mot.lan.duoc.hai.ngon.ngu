import json, re, collections
D=json.load(open('days.json'))
sd=json.load(open('sd_dump.json'))['aumap']; ls=json.load(open('ls_keys.json')); cn=json.load(open('cn_keys.json'))
def nen(s): s=s.lower().replace('’',"'"); return re.sub(r"[^a-z0-9' ]",'',re.sub(r'\s+',' ',s)).strip()
def nzh(s): return re.sub(r'[^一-鿿A-Za-z0-9]','',s)
bank={'en':set(),'zh':set()}
for k in list(sd)+ls:
    l,t=k.split(':',1)
    if l in bank: bank[l].add(nen(t) if l=='en' else nzh(t))
for k in cn:
    l,t=k.split('|',1)
    if l in bank: bank[l].add(nen(t) if l=='en' else nzh(t))
vm=json.load(open('repo/chuong-trinh/cong-cu/video-canopy/canopy_video_manifest.json'))
vid={'en':set(),'zh':set()}
for v in vm:
    for it in v['items']: vid['en'].add(nen(it['en'])); vid['zh'].add(nzh(it['zh']))
res={}
for l,N in (('en',nen),('zh',nzh)):
    for k in ('tu','cum','cau'):
        occ=[]; 
        for d in D:
            for x in d[l][k]:
                t=x[1] if k=='tu' else x
                lab=x[0] if k=='tu' else ''
                occ.append((N(t),lab,d['unit']))
        u={}
        for t,lab,unit in occ:
            if t and t not in u: u[t]=lab
        have=[t for t in u if t in bank[l]]; invid=[t for t in u if t not in bank[l] and t in vid[l]]
        new=[t for t in u if t not in bank[l] and t not in vid[l]]
        chars=sum(len(t) for t in new)
        res[(l,k)]=dict(luot=len(occ),khac=len(u),co_san=len(have),trung_video=len(invid),moi=len(new),ky_tu_moi=chars,
                       moi_ma=sum(1 for t in new if u[t].startswith('Mới')), moi_on=sum(1 for t in new if u[t].startswith('Ôn')))
        res[(l,k)]['mau_moi']=new[:12]
for k,v in res.items(): print(k, {a:b for a,b in v.items() if a!='mau_moi'}); print('   ', v['mau_moi'])
json.dump({f'{a}_{b}':v for (a,b),v in res.items()},open('audio_grid.json','w'),ensure_ascii=False,indent=1)
print('bank',len(bank['en']),len(bank['zh']),'video',len(vid['en']),len(vid['zh']))
