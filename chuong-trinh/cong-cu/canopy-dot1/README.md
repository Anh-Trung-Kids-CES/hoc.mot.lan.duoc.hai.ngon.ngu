# Canopy · đợt 1 giọng + tranh (chuẩn bị 14/12/2026, chưa chạy vì chưa có key)
- `dot1_muc.json`: 2.591 mục từ/cụm/câu 120 ngày cần tạo giọng (đã áp sửa tiếng Trung + quyết định của chị); `seg` = đoạn đọc + file tên đã duyệt chèn vào.
- Lời thầy Nam: `loi_thay_en_zh.json` (165 câu Anh – Trung), `loi_thay_vi_caunoi.txt` (120), `loi_thay_vi_khac.txt` (52). Giọng Puck.
- Rà tiếng Trung: `kiem_zh_ketqua.json`, `kiem_loithay_ketqua.json`, `kiem_doc_lap_ketqua.json`; pinyin chuẩn để nghe kiểm: `pinyin_chuan.json`.
- Tranh: `tranh_list.json` → `img_jobs.json` (65 tờ 3×3 2K, nét A), tờ mẫu `ref_canopy.jpg` (đã bỏ cô Hươu).
- Chạy (trong thư mục này): `python3 tools/make_audio_req.py` → `req/req_aud_*.json`; `python3 tools/make_img_req.py img_jobs.json ref_canopy.jpg req`; gửi lô `GEMINI_API_KEY=… python3 tools/gem_batch.py submit req/X.json --max-requests 400`; lấy về `fetch`; nghe kiểm `make_asr_req.py` + `read_asr.py`; ghép `assemble.py`.
- Kế hoạch web 120 ngày: `KeHoach_WebCanopy120_1412.md`.
