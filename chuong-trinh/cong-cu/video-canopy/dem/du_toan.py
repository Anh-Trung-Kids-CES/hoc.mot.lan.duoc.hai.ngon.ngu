"""Dự toán giọng + tranh web Canopy 120 ngày (và phần dùng chung với 48 video). Giá Gemini tra 14/12/2026."""
import json,re
D=json.load(open('days.json')); A=json.load(open('audio_grid.json'))
EN_S_PER_WORD=0.55; ZH_S_PER_CHAR=0.42; PAD=0.4   # nhịp đọc cho trẻ Canopy, cộng khoảng lặng đầu-cuối
# 1) Mục trong khung 120 ngày (đếm thật, chưa có trong kho giọng, chưa trùng 48 video)
def dur_en(nclip,chars): return nclip*PAD + chars/5.6*EN_S_PER_WORD   # ~5,6 ký tự/chữ kể cả dấu cách
def dur_zh(nclip,chars): return nclip*PAD + chars*ZH_S_PER_CHAR
rows=[]
for k,lab in (('tu','Từ'),('cum','Cụm từ'),('cau','Câu')):
    e=A[f'en_{k}']; z=A[f'zh_{k}']
    rows.append((f'{lab} (khung 120 ngày)',e['moi'],z['moi'],dur_en(e['moi'],e['ky_tu_moi']),dur_zh(z['moi'],z['ky_tu_moi'])))
# 2) Văn bản unit chưa viết (U1 T1 đã có): ước theo bản mẫu U1 – T1 66 câu EN / 59 câu ZH, 1517 ký tự / 342 chữ Hán
T1=(66,1517,59,342); K_T3T6=0.6   # big book + truyện anh em ≈ 60% truyện khung
n_en=round(T1[0]*(1+K_T3T6)); c_en=T1[1]*(1+K_T3T6); n_zh=round(T1[2]*(1+K_T3T6)); c_zh=T1[3]*(1+K_T3T6)
rows.append(('Truyện khung + big book + truyện anh em (12 unit, ƯỚC)',n_en*12,n_zh*12,dur_en(n_en,c_en)*12,dur_zh(n_zh,c_zh)*12))
# 3) Lời cô Hươu Anh–Trung (bộ dùng chung)
co=[('khen, đúng/sai, nhắc, xong bước/ngày (có biến thể)',45,1.6),('lời dẫn ~30 dạng bài',30,3.0),('câu hỏi khuôn trong bài',30,2.0),('giới thiệu ngày (theo unit, loại ngày)',60,3.0)]
n=sum(x[1] for x in co); s=sum(x[1]*x[2] for x in co)
rows.append(('Lời cô Hươu Anh – Trung',n,n,s,s*1.1))
# 4) Lời cô Hươu tiếng Việt (chỉ chỗ khó)
vi=[('dạng bài mới (2 lần đầu)',25,5),('dạng đề Starters/YCT lần đầu',25,7),('ghi chú Cầu nối giống/khác',120,6),('ngữ pháp khó (chọn lọc)',60,6)]
nvi=sum(x[1] for x in vi); svi=sum(x[1]*x[2] for x in vi)
tot_en=sum(r[1] for r in rows); tot_zh=sum(r[2] for r in rows); sec=sum(r[3]+r[4] for r in rows)+svi
REDO=1.3
tok=sec*REDO*25
p_std=tok/1e6*9.0; p_batch=tok/1e6*4.5
asr=sec*REDO*32/1e6*0.15
print('| Phần | Clip Anh | Clip Trung | Phút |'); 
for r in rows: print(f'| {r[0]} | {r[1]} | {r[2]} | {(r[3]+r[4])/60:.0f} |')
print(f'| Lời cô Hươu tiếng Việt | {nvi} clip | | {svi/60:.0f} |')
print(f'TỔNG clip {tot_en+tot_zh+nvi}, {sec/60:.0f} phút; tính tạo lại 30%: {sec*REDO/60:.0f} phút = {tok/1e3:.0f}k token')
print(f'Giá 3.8 Flash TTS: thường ${p_std:.2f}, batch ${p_batch:.2f}; năm 2027 gấp đôi. Nhận dạng giọng kiểm (2.5-flash-lite batch) ${asr:.2f}')
# Tỉ lệ tiếng Việt theo lượt phát
plays=120*(35+8+1); vi_plays=25*2+25*2+120+60+120
print(f'Lượt lời cô cả khoá ~{plays}; lượt tiếng Việt ~{vi_plays} = {vi_plays/plays*100:.1f}% (trần 30%)')
# TRANH
I=json.load(open('img_words.json'))
words=len([w for w in I['draw'] if w not in I['old_w']])-25
phr=round((len(I['phrases'])-27)*0.5)
ex=300; scenes=46*12
grid9=(words+phr+ex)/9; grid4=scenes/4
cost=(grid9+grid4)*0.0252
print(f'Tranh: từ {words}, cụm {phr}, tranh bài/dạng đề {ex}, cảnh truyện {scenes} (ƯỚC) → {words+phr+ex+scenes} tranh')
print(f'Lưới 3×3 2K: {grid9:.0f} tờ; lưới 2×2 2K: {grid4:.0f} tờ; batch $0,0252/tờ → ${cost:.2f}; vẽ lại 30% → ${cost*1.3:.2f}')
print('Từ Ôn (nét 21 ngày) nếu vẽ lại nét Canopy: ~130 tranh → +', f'${130/9*0.0252*1.3:.2f}')
