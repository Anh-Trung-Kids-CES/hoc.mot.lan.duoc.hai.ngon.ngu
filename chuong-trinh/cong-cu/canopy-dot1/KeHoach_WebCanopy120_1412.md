# Kế hoạch dựng web Canopy 120 ngày (chị chốt 14/12/2026)

## Chị đã chốt
- Link riêng: kho GitHub mới `Anh-Trung-Kids-CES/canopy` (Public, GitHub Pages) → anh-trung-kids-ces.github.io/canopy/. Chị tạo kho trống; Claude không tự tạo kho.
- Dùng chung tài khoản với web Little Seed / Seedling (cùng tên miền github.io của tổ chức, cùng máy chủ lớp Google Sheet), tiến độ Canopy tính lại từ 0; ví sao, thú cưng mang sang.
- Dựng cả 120 ngày một lần (không làm U1 mẫu trước).
- Mọi bố cục, kiểu bài, Hộp ôn, nghỉ mắt, Phép thuật lời nói, Phòng đổi quà… theo web Seedling (`seedling/` trong kho `hoc.mot.lan.duoc.hai.ngon.ngu`). Phòng đổi quà: skill game-doi-thuong-hoc-sao, mã mẫu kho `ces-training/anh-trung-kids-cuoc-thi-7-chang` (chỉ đọc), bản đang chạy ở `chung/qua/`.
- Thầy Nam thay cô Hươu ở mọi chỗ (ảnh `chuong-trinh/cong-cu/video-canopy/nhan-vat/thay_to_mau_canopy.webp`, giọng Puck). Lời khen, đúng, sai, nhắc: Anh – Trung song song; tiếng Việt ≤30%, chỉ chỗ khó (dạng bài mới, dạng đề lần đầu, cầu nối, ngữ pháp).

## Nguồn
- Nội dung 120 ngày: khung `chuong-trinh/cong-cu/khung/grid/out/canopy-a/b/c.json` (nhánh `canopy-khung-1412`, đã áp sửa tiếng Trung 14/12). Mỗi ngày có tu/cum/cau/truyen/video Anh – Trung.
- Mục giọng + tranh đợt 1 đã chuẩn bị (scratchpad phiên 14/12, cần dựng lại ở phiên mới): danh sách lọc (`dot1/parse2.py`, `build_voice.py`), lời thầy (`loi_thay_en_zh.json`, `loi_thay_vi_caunoi.txt`, `loi_thay_vi_khac.txt`), lệnh vẽ (`img_jobs.py`, `tranh_list.py`), công cụ lô (`tools/`). **Các file này nằm trong máy làm việc tạm; phiên mới nên lưu chúng vào kho trước (thư mục `chuong-trinh/cong-cu/canopy-dot1/`).**

## Khuôn dữ liệu web Seedling (window.SD) để sinh Canopy
- Gốc: who, days{n: {n, unit, unitname, kind, part, week, before, t, story, hero, goal, bg, video, steps[]}}, lop, map[{key,name,topic,story,chang,unit,img,items[["day",n],["lop",n]]}], soon, vi, vi_a, vi_t, bg, reader, units_q, aumap (câu → file), vi_tx.
- Dạng bước: nen (cards en/zh/py/img/a_en/a_zh/on), the (thẻ từ mới), truyen (title, title_zh, scenes[who,img,en,zh,py,a_en,a_zh]), pdn (model_first, bridge, items), game (vận động: qs m=pic say opts ans), noi (turns img say[t,l,w,a]), meo (mẹo âm – Canopy thay bằng ghi chú cầu nối của thầy), hoi (rounds l qs q opts ans img), loi, goi (Gọi lại), de (dạng đề: say, opts, imgs, ans), lam, tl (YCT nghe – trả lời), bb, ve (Canopy chưa có: big book/truyện đợt 2; vè đã thay bằng bài hát).
- Lời cô Hươu tiếng Việt đang ở SD.vi / vi_a (start, listen, touch, turn, ok, ok2, retry, sai1, later, speak…): Canopy đổi sang cặp Anh – Trung của thầy Nam (khen k01–k15, đúng d01–d08, sai s01–s08, nhắc n01–n10, xong x01–x04), sửa lõi `seedling-app.js` để phát Anh rồi Trung.
- Phụ thuộc ngoài thư mục seedling/: `chung/` (tai-khoan-con.js, qua/, mo-unit-dau.js), `little-seed/` (bigbook), `chuong-trinh/ve48/`. Kho canopy mới phải chép đủ hoặc bỏ phần không dùng.

## Cấu trúc bản đồ Canopy
- Mở khoá ngày 1–4 (ôn Seedling); chặng 1: Unit 1–4 (ngày 5–36) + Ôn chặng 1 (37–40); chặng 2: Unit 5–8 (41–72) + Ôn chặng 2 (73–76); chặng 3: Unit 9–12 (77–108); Cuối khoá 109–112; Lễ hội 113–120 (nghe hiểu, không kiểm tra). Mỗi unit 8 ngày; Rồng trùm mỗi unit.
- Unit: 1 Time & Date 1 · 2 Time & Date 2 · 3 My day · 4 Hobby · 5 Places · 6 Jobs · 7 Transport · 8 Zoo · 9 Farm · 10 Nature · 11 Where things are · 12 Restaurant.

## Còn chặn
- Kho `canopy` chưa tạo; key Gemini chưa dán (tranh, giọng đợt 1 ≈3,5 USD, đã sẵn lệnh).
- Truyện khung U2–U12, big book, truyện anh em: đợt 2, sau khi chị duyệt lời; web dùng đoạn truyện ngày trong khung trước.

## Thứ tự làm (phiên mới, Opus)
1. Lưu bộ chuẩn bị đợt 1 vào kho; chép khuôn web Seedling sang kho canopy.
2. Viết `build_canopy.py` sinh window.SD 120 ngày từ khung; sửa lõi cho lời thầy Nam Anh – Trung.
3. Chạy lô giọng + tranh (khi có key), nghe kiểm 2 lần, soi ô tranh, gắn vào aumap / img.
4. Chạy thử tự động cả 120 ngày (kiểu `kiem-tra-choi-het.py`), kiểm điện thoại, đẩy lên Pages, gửi chị link.
