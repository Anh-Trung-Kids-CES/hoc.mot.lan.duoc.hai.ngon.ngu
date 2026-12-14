import json,re,sys
sys.path.insert(0,'../repo/goc/chuong-trinh/cong-cu'); sys.path.insert(0,'.')
from pinyin_chuan import py
from stories import STORIES
rows=json.load(open('sheet48.json'))
FIX={
'C03':"clock=钟|o'clock=点|what time=几点|now=现在|minute=分钟",
'C05':"yesterday=昨天|today=今天|tomorrow=明天|date=几号|day=天",
'C06':"birthday=生日|cake=蛋糕|long noodles=长寿面|China=中国|present=礼物",
'C08':"present=礼物|card=卡片|make=做|football=足球|kick=踢|birthday=生日",
'C09':"get up=起床|wash my face=洗脸|brush my teeth=刷牙|breakfast=早饭|morning=早上|every day=每天",
'C10':"morning=早上|lunch=午饭|evening=晚上|dinner=晚饭|sleep=睡觉|have a bath=洗澡",
'C11':"Saturday=星期六|get up=起床|talk=说话|breakfast=早饭|every day=每天",
'C12':"get up=起床|wash my face=洗脸|breakfast=早饭|go to school=上学|what time=几点|half=半",
'C15':"hobby=爱好|read=看书|sing=唱歌|draw=画画|watch TV=看电视|music=音乐",
'C16':"talent=才艺|ride a bike=骑自行车|catch the ball=接球|phone=打电话|take a photo=照相",
'C23':"job=工作|student=学生|chef=厨师|dentist=牙医|employee=员工|everyone=大家",
'C24':"job=工作|dentist=牙医|employee=员工|student=学生|everyone=大家",
'C30':"tall=高|short=矮|long=长|big=大|small=小|neck=脖子|tail=尾巴|legs=腿",
'C32':"zoo=动物园|tiger=老虎|panda=熊猫|snake=蛇|it=它|but=可是",
'C35':"duck=小鸭子|swan=天鹅|ugly=不漂亮|pretty=漂亮|grey=灰色|little=小",
'C36':"chicken=鸡|swan=天鹅|sheep=羊|horse=马|sorry=对不起|first=第一",
'C37':"tree=树|flower=花|river=河|mountain=山|see=看见",
'C40':"mountain=山|beach=海边|jellyfish=水母|sky=天空|river=河",
'C42':"in the tree=树上|home=家|bird=鸟|cat=猫|dog=狗|in front of=前面",
'C44':"cat=猫|in the tree=树上|box=盒子|home=家|near=近|between=中间",
'C48':"menu=菜单|waiter=服务员|want=想|ask=问|please=请",
}
ST={s[0]:s for s in STORIES}
SPY={(c,i):p for c,i,z,p in json.load(open('stories_py.json'))}
def fixpy(p):
    R=[('zhōngguó','Zhōngguó'),('shēngrìkuàilè','shēngrì kuàilè'),('kànshū','kàn shū'),('huàhuà','huà huà'),('yì qǐ','yìqǐ'),('xiǎngyào','xiǎng yào'),('hòumian','hòumiàn'),('méi yǒu','méiyǒu')]
    for a,b in R: p=p.replace(a,b)
    n=[0]
    def q(m):
        n[0]+=1; return '“' if n[0]%2 else '”'
    p=re.sub(r'"\s*',q,p).replace(':“',': “').replace('”“','” “')
    V='a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ'
    return re.sub(r'(^|[.!?]\s+|[!?]”?\s*|“)(['+V+'])',lambda m:m.group(1)+m.group(2).upper(),p)
def pairs(s):
    out=[]
    for part in s.split(' / '):
        en,zh=part.rsplit(' · ',1) if ' · ' in part else (part,'')
        out.append((en.strip(),zh.strip()))
    return out
M=[]
for r in sorted(rows,key=int):
    v=rows[r]; code=v[2][:3]
    if code in FIX: W=[tuple(x.split('=')) for x in FIX[code].split('|')]
    else:
        en,zh=v[6].split(' · ',1); W=list(zip([w.strip() for w in en.split(',')],[w.strip() for w in zh.split('、')]))
    P=pairs(v[7]); S=pairs(v[8])
    items=[]
    for part,lst in (('tu',W),('cum',P)):
        for en,zh in lst: items.append({'phan':part,'en':en,'zh':zh,'py':py(zh,noi=True)})
    if code in ST:
        for i,(pic,en,zh) in enumerate(ST[code][4],1):
            items.append({'phan':'truyen','en':en,'zh':zh,'py':SPY[(code,i)],'tranh':pic})
    else:
        for en,zh in S: items.append({'phan':'cau','en':en,'zh':zh,'py':fixpy(py(zh,noi=True))})
    M.append({'ma':code,'unit':v[1],'ten':v[2],'loai':v[5],'nguon_en':v[3],'nguon_zh':v[4],'items':items})
json.dump(M,open('canopy_video_manifest.json','w'),ensure_ascii=False,indent=1)
n=sum(len(m['items']) for m in M)
print(len(M),'video',n,'mục')
