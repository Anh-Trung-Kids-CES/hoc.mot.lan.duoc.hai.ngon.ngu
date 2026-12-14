"""Đóng gói web Canopy từ khuôn web Seedling (kho hoc.mot.lan.duoc.hai.ngon.ngu, chỉ đọc) — chép một chiều, không sửa kho gốc.

    python3 cong-cu/dong_goi.py <kho hoc.mot.lan.duoc.hai.ngon.ngu>

1) Chép lõi web Seedling + chung/ (tài khoản, Phòng đổi quà) + little-seed/ (bigbook) + ve48/ vào gốc kho canopy.
2) Đổi đường dẫn ../seedling/tai-nguyen/ → tai-nguyen/, ../chung/ → chung/ … (web Canopy nằm ở gốc kho).
3) Đổi tên khoá, cô Hươu/cô Lan → thầy Nam, khoá lưu tiến độ riêng (cnp-progress), đăng nhập dùng chung (sdl-dang-nhap).
4) Chép đúng những tranh, tiếng mà web dùng (không chép cả 1,7 GB).
Chạy SAU build_canopy.py (cần canopy-data.js, xem-them-data.js).
"""
import os, re, sys, shutil, json, glob

KHO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '../hoc.mot.lan.duoc.hai.ngon.ngu')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SD = os.path.join(KHO, 'seedling')

APP = ['index.html', 'core.css', 'canopy.css', 'ls.css', 'bo-sung.css', 'bo-cuc.css', 'qua.css', 'khen.css', 'dien-thoai.css',
       'seedling.css', 'seedling-48.css', 'vinh-danh.css', 'xem-them.css', 'phep-thuat.css', 'san-khau.css',
       'seedling-may-chu.js', 'seedling-thuong.js', 'seedling-on.js', 'seedling-co.js', 'seedling-reader.js', 'seedling-app.js',
       'seedling-head.js', 'seedling-bai-moi.js', 'seedling-nghi.js', 'seedling-vinh-danh.js', 'seedling-xem-them.js',
       'phep-thuat-du-lieu.js', 'phep-thuat.js', 'seedling-san-khau.js']
OTHER = {'chung/tai-khoan-con.js': 'chung/tai-khoan-con.js', 'chung/mo-unit-dau.js': 'chung/mo-unit-dau.js',
         'chung/qua/qua-noi.js': 'chung/qua/qua-noi.js', 'chung/qua/qua.js': 'chung/qua/qua.js',
         'chung/qua/qua-choi.js': 'chung/qua/qua-choi.js', 'chung/qua/qua-choi.css': 'chung/qua/qua-choi.css',
         'chung/qua/qua-sau.js': 'chung/qua/qua-sau.js', 'chung/qua/qua-tu.js': 'chung/qua/qua-tu.js',
         'little-seed/bigbook.js': 'little-seed/bigbook.js', 'little-seed/bb-ve.js': 'little-seed/bb-ve.js',
         'little-seed/bigbook.css': 'little-seed/bigbook.css'}
# vè 48 buổi KHÔNG chép: Canopy thay vè bằng bài hát (chị chốt 14/12)

# đổi chữ / đường dẫn (thứ tự quan trọng: cụm dài trước)
SUB = [
    ('../seedling/tai-nguyen/huong-dan-qua/', 'tai-nguyen/cp/huong-dan-qua/'),   # lời cô Hươu thu sẵn ở Phòng quà: Canopy chưa có giọng thầy → im, hiện chữ
    ('../seedling/tai-nguyen/', 'tai-nguyen/'), ('../little-seed/', 'little-seed/'), ('../chung/', 'chung/'),
    ('../chuong-trinh/ve48/', 've48/'),
    ("location.pathname.includes('/little-seed/') ? '../seedling/' : ''", "''"),
    ("localStorage.getItem(k)", "localStorage.getItem(k)"),
    ("'sdl-progress'", "'cnp-progress'"),
    ("const LOP = 'sd', KEY = 'sdl';", "const LOP = 'sd', KEY = 'cnp', KHO_TD = 'cp';"),
    ("KEY + '-dang-nhap'", "'sdl-dang-nhap'"),
    ('<title>Seedling Anh – Trung</title>', '<title>Canopy Anh – Trung</title>'),
    ('Seedling · Hạt mầm vươn cao', 'Canopy · Tán lá vươn xa'), ('Bản đồ Seedling', 'Bản đồ Canopy'),
    ('🌱 Seedling', '🌳 Canopy'), ('Bé Seedling', 'Bé Canopy'), ('Bạn nhỏ Seedling', 'Bạn nhỏ Canopy'),
    ('Về đích Seedling', 'Về đích Canopy'), ('Lớp Seedling', 'Lớp Canopy'), ('<span>Seedling<br>Anh – Trung</span>', '<span>Canopy<br>Anh – Trung</span>'),
    ('48 buổi · ${TOTAL_DAYS} ngày web · 26 tuần', '60 buổi · ${TOTAL_DAYS} ngày web · 30 tuần'),
    ('Anh – Trung – Kids · lớp offline', 'Anh – Trung – Kids · Canopy'), ('🌱 Seedling · lớp offline', '🌳 Canopy'),
    ("4: 'Về đích · ôn và thi thử'", "4: ''"),
    ("3: 'Chặng 3 · Unit 9–12'", "3: 'Chặng 3 · Unit 9–12 · Cuối khoá · Lễ hội'"),
    ("1: 'Chặng 1 · Unit 1–4'", "1: 'Chặng 1 · Mở khoá · Unit 1–4'"),
    ('Thẻ nền Little Seed', 'Ôn nhanh'), ('Từ Little Seed dạy lại', 'Từ con đã học'), ('Nền Little Seed · chạm', 'Ôn nhanh · chạm'),
    ('Thư của cô Hươu', 'Thư của thầy Nam'), ('cô Hươu', 'thầy Nam'), ('Cô Hươu', 'Thầy Nam'),
    ('Buổi học với cô Lan · 90 phút', 'Buổi học online · 60 phút'), ('ngày web này cô Lan dạy kỹ', 'ngày web này thầy cô dạy kỹ'),
    ('Đây là những câu cô Lan nói trên lớp.', 'Đây là những câu thầy cô nói trên lớp.'),
    ("Cô Lan thưởng con", 'Thầy cô thưởng con'), ('cô Lan', 'thầy cô'), ('Cô Lan', 'Thầy cô'),
    ('Cô nói mẫu, con nghe nhé', 'Thầy nói mẫu, con nghe nhé'), ('Cô chưa nghe thấy', 'Thầy chưa nghe thấy'),
    ('Cô nghe thấy', 'Thầy nghe thấy'), ('Cô thưởng con', 'Thầy cô thưởng con'), ('Câu cô nói mỗi buổi', 'Câu thầy cô nói mỗi buổi'),
    ('Thẻ nền Little Seed → thẻ từ mới', 'Ôn nhanh → thẻ từ mới'),
    ('the_gioi_seed.webp', 'the_gioi_canopy.webp'), ("ic: 'ls_o_nhin_chu'", "ic: 'cx_o_words'"),
]
# câu chỉ thay trong các file JS/HTML lõi (không đụng dữ liệu, kho từ)
SKIP_SUB = {'chung/qua/qua-tu.js', 'phep-thuat-du-lieu.js'}


def sub(text, name):
    for a, b in SUB:
        if name in SKIP_SUB and not a.startswith('../'):
            continue
        text = text.replace(a, b)
    return text


def put(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True)
    open(p, 'w', encoding='utf8').write(text)


# ---------------------------------------------------------------- 1–3. lõi web
for f in APP:
    put(f, sub(open(os.path.join(SD, f), encoding='utf8').read(), f))
for s, d in OTHER.items():
    put(d, sub(open(os.path.join(KHO, s), encoding='utf8').read(), d))

# index.html: dữ liệu Canopy + lớp Canopy
ix = open(os.path.join(ROOT, 'index.html'), encoding='utf8').read()
ix = re.sub(r'<script src="seedling-data\.js[^"]*"></script>', '<script src="canopy-data.js?v=CPV"></script>', ix)
ix = ix.replace('<script src="seedling-app.js?v=20261118a"></script>',
                '<script src="seedling-app.js?v=20261118a"></script>\n<script src="canopy-noi.js?v=CPV"></script>\n<script src="canopy-thay.js?v=CPV"></script>')
ix = ix.replace('<script src="xem-them-data.js"></script>', '<script src="xem-them-data.js?v=CPV"></script>')
ix = ix.replace('<link rel="stylesheet" href="san-khau.css">', '<link rel="stylesheet" href="san-khau.css">\n<link rel="stylesheet" href="cp.css?v=CPV">')
ix = ix.replace('tai-nguyen/nhan-vat/huou_huou1_a.webp', 'tai-nguyen/cp/nhan-vat/thay_nam_mat.webp')
ix = ix.replace('<script src="chung/qua/qua-sau.js?v=20261126f"></script>',
                '<script src="chung/qua/qua-sau.js?v=20261126f"></script>\n<script src="canopy-sau.js?v=CPV"></script>')
import time
ix = re.sub(r'<link rel="stylesheet" href="\.\./chuong-trinh/ve48/[^"]*">|<link rel="stylesheet" href="ve48/[^"]*">', '', ix)
ix = re.sub(r'<script src="(?:\.\./chuong-trinh/)?ve48/[^"]*"></script>\n?', '', ix)
ix = ix.replace('CPV', time.strftime('%Y%m%d%H%M'))
put('index.html', ix)

# phép thuật lời nói: Canopy ôn phép của Seedling theo vòng (phép riêng của Canopy làm sau khi có tranh)
pt = open(os.path.join(ROOT, 'phep-thuat.js'), encoding='utf8').read()
pt = pt.replace("function unitOf(d) { const x = SDATA()[d]; return x ? String(x.unit) : ''; }",
                "function unitOf(d) { return 'Ôn'; }   // Canopy: ôn phép Seedling")
pt = re.sub(r"function learnedBefore\(d\) \{.*?\n  \}\n",
            "function learnedBefore(d) { const o = ORDER.slice(), k = (d * 3) % o.length; return o.slice(k).concat(o.slice(0, k)); }\n",
            pt, count=1, flags=re.S)
put('phep-thuat.js', pt)

# ---------------------------------------------------------------- 4. tài nguyên
COPY_DIRS = ['trang', 'nhan-vat', 'qua', 'thu-cung', 'phep-thuat', 'the', 'huong-dan']
n_copy = 0


def cp(src, dst):
    global n_copy
    if not os.path.exists(src):
        return False
    d = os.path.join(ROOT, dst)
    if os.path.exists(d) and os.path.getsize(d) == os.path.getsize(src):
        return True
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy2(src, d); n_copy += 1
    return True


for d in COPY_DIRS:
    for f in glob.glob(os.path.join(SD, 'tai-nguyen', d, '**', '*'), recursive=True):
        if os.path.isfile(f):
            cp(f, os.path.relpath(f, SD))
# thầy Nam thay mọi hình cô Hươu / cô Lan
for old in ('huou_huou1_a', 'huou_huou2_a', 'nv_lan_a'):
    cp(os.path.join(ROOT, 'tai-nguyen', 'cp', 'nhan-vat', 'thay_nam_a.webp'), f'tai-nguyen/nhan-vat/{old}.webp')

ASSET = re.compile(r'((?:tai-nguyen|little-seed)/[\w\-./%]+?\.(?:webp|png|jpg|jpeg|mp3|svg|json|gif))')
texts = [os.path.join(ROOT, f) for f in APP] + [os.path.join(ROOT, d) for d in OTHER.values()] + \
        [os.path.join(ROOT, 'canopy-data.js'), os.path.join(ROOT, 'xem-them-data.js')]
refs = set()
for t in texts:
    if os.path.exists(t):
        refs |= set(ASSET.findall(open(t, encoding='utf8').read()))
# phép thuật: tranh đồ vật + tiếng mẫu
ptd = open(os.path.join(SD, 'phep-thuat-du-lieu.js'), encoding='utf8').read()
for m in re.findall(r'"src":"([^"]+)"', ptd):
    refs.add('tai-nguyen/' + m + '.webp')
miss = []
for r in sorted(refs):
    if r.startswith('tai-nguyen/cp/'):
        continue
    if r.startswith('little-seed/'):
        ok = cp(os.path.join(KHO, r), r)
    else:
        ok = cp(os.path.join(SD, r), r)
    if not ok:
        miss.append(r)
print('chép', n_copy, 'file · tham chiếu', len(refs), '· không thấy', len(miss))
json.dump(miss, open(os.path.join(ROOT, 'cong-cu', 'thieu_tai_nguyen.json'), 'w'), indent=0)
