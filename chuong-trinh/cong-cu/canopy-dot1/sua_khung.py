"""Áp các thay đổi chị duyệt 14/12 (rà tiếng Trung đợt 1) vào khung canopy-a/b/c, sửa cả pinyin đi kèm."""
import json, re, sys
G = sys.argv[1]
PYL = r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü'’]"
SIMPLE = [('三日 sān rì', '三号 sān hào'),
          ('喜欢阅读', '喜欢看书'), ('xǐhuan yuèdú', 'xǐhuan kàn shū'),
          ('加六根蜡烛', '放六根蜡烛'), ('jiā liù gēn', 'fàng liù gēn'),
          ('我们吃梨', '我们吃苹果'), ('wǒmen chī lí', 'wǒmen chī píngguǒ'),
          ('一些梨', '一些苹果'), ('yìxiē lí', 'yìxiē píngguǒ'),
          ('吃早饭的时候不说话！', '吃早饭的时候别说话！'), ('de shíhou bù shuōhuà!', 'de shíhou bié shuōhuà!'),
          ('和朋友说话、玩', '和朋友玩'), ('hé péngyou shuōhuà, wán', 'hé péngyou wán'),
          ('看操场！女孩是Sue', '看，操场上的女孩是Sue'), ('Kàn cāochǎng! Nǚhái shì Sue', 'Kàn, cāochǎng shang de nǚhái shì Sue'),
          ('Bông星星在树上边', '星星在树上边'), ('Bông xīngxing zài shù shàngbian', 'xīngxing zài shù shàngbian'),
          ('eat pears and drink lime juice', 'eat apples and drink lime juice'), ('and some pears', 'and some apples'),
          ('后 hòu (= after; 后来 = then)', '后来 hòulái (= then)')]
TU_ONLY = [('一点 yī diǎn', '一点钟 yī diǎn zhōng')]
CUM_ONLY = [('是员工 shì yuángōng', '在公司工作 zài gōngsī gōngzuò')]
DATE_ZH = re.compile(r'(星期[一二三四五六天日几])，((?:[一二三四五六七八九十几]+月)[一二三四五六七八九十几]+号)')
DATE_PY = re.compile(r"([Xx]īngqī ?" + PYL + r"*), (" + PYL + r"+ ?yuè " + PYL + r"+ hào)")
def fix_py(m):
    a, b = m.group(1), m.group(2)
    if a[0] == 'X': a = 'x' + a[1:]; b = b[0].upper() + b[1:]
    return f'{b}, {a}'
cnt = {}
def rep(s, a, b):
    if a in s: cnt[a] = cnt.get(a, 0) + s.count(a)
    return s.replace(a, b)
for p in 'abc':
    f = f'{G}/out/canopy-{p}.json'; x = json.load(open(f))
    def walk(o, field=''):
        if isinstance(o, dict): return {k: walk(v, k) for k, v in o.items()}
        if isinstance(o, list): return [walk(v, field) for v in o]
        if not isinstance(o, str): return o
        s = o
        for a, b in SIMPLE: s = rep(s, a, b)
        if field == 'tu':
            for a, b in TU_ONLY: s = rep(s, a, b)
        if field == 'cum':
            for a, b in CUM_ONLY: s = rep(s, a, b)
        n1 = len(DATE_ZH.findall(s)); s = DATE_ZH.sub(lambda m: f'{m.group(2)}，{m.group(1)}', s)
        n2 = len(DATE_PY.findall(s)); s = DATE_PY.sub(fix_py, s)
        if n1: cnt['ngày tháng (chữ)'] = cnt.get('ngày tháng (chữ)', 0) + n1
        if n2: cnt['ngày tháng (pinyin)'] = cnt.get('ngày tháng (pinyin)', 0) + n2
        return s
    x = walk(x); json.dump(x, open(f, 'w'), ensure_ascii=False, indent=1)
for k, v in cnt.items(): print(v, k)
