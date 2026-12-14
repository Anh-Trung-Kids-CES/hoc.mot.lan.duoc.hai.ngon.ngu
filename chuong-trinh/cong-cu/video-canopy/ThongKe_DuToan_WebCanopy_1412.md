# Thống kê tranh, giọng và dự toán web Canopy 120 ngày (14/12/2026)

Nguồn đếm: khung `canopy-a/b/c.json` (nhánh `canopy-khung-1412`), bản thí điểm bài tập U5–U7, kho giọng Seedling + Little Seed + Canopy 21 ngày, kho tranh Canopy cũ. Script: `dem/parse_grid.py`, `dem/count.py`, `dem/du_toan.py` (cùng thư mục này).

## 0. Hiện trạng
- Có: nội dung 120 ngày (từ, cụm, câu, truyện, video theo ngày); truyện khung mẫu U1; bài tập thí điểm U5–U7 (8 ngày/unit).
- Chưa có: web Canopy 120 ngày; bài tập của 117 ngày còn lại; truyện khung U2–U12, big book, truyện anh em (mới có ý). Phần này tính bằng ƯỚC theo bản mẫu U1.

## 1. Giọng đọc (chỉ tính mục chưa có trong kho giọng)
| Phần | Clip Anh | Clip Trung | Phút |
|---|---|---|---|
| Từ (khung 120 ngày) | 239 | 194 | 8 |
| Cụm từ | 317 | 276 | 22 |
| Câu (kể cả câu luyện đề) | 898 | 737 | 114 |
| Truyện khung + big book + truyện anh em, 12 unit (ƯỚC) | 1.272 | 1.128 | 110 |
| Lời cô Hươu Anh – Trung (bộ dùng chung) | 165 | 165 | 14 |
| Lời cô Hươu tiếng Việt (chỉ chỗ khó) | 230 clip | | 23 |
| **Tổng** | | | **291 phút** (≈ 378 phút nếu tạo lại 30%) |

- Đã có sẵn trong kho, không tạo lại: 181 từ Anh, 176 từ Trung, 88 cụm, 97 câu.
- Trùng với 48 video: 196 mục Anh, 201 mục Trung, tạo một lần dùng cho cả hai.

## 2. Tranh (nét Canopy)
| Loại | Số tranh | Cách vẽ |
|---|---|---|
| Từ (bỏ 35 tranh Canopy cũ, bỏ từ chức năng) | ~300 | lưới 3×3, 2K |
| Cụm từ (khoảng nửa dùng lại tranh từ) | ~190 | lưới 3×3, 2K |
| Tranh bài tập, dạng đề Starters/YCT | ~300 (ƯỚC) | lưới 3×3, 2K |
| Cảnh truyện khung, big book, truyện anh em | ~550 (ƯỚC, ~46/unit) | lưới 2×2, 2K |
| **Tổng** | **~1.340** | 88 tờ 3×3 + 138 tờ 2×2 |
- Từ Ôn (~130) đang có tranh nét 21 ngày. Vẽ lại nét Canopy thêm ~0,5 USD.

## 3. Giá (trang giá Gemini API, tra 14/12/2026)
- Giọng: `gemini-3.8-flash-tts`: gói miễn phí có; trả phí $9/1M token âm thanh, batch $4,50 (25 token/giây). **Từ 01/01/2027 giá gấp đôi.**
- Tranh: `gemini-nano-banana-2.1` batch 2K $0,0252/tờ (không có gói miễn phí).
- Nghe kiểm thanh điệu: `gemini-2.5-flash-lite` batch $0,15/1M token âm thanh.

| Khoản | USD |
|---|---|
| Giọng web (batch, tạo lại 30%) | 2,55 (thường 5,11; gói miễn phí 0 nếu đủ hạn mức) |
| Nghe kiểm | 0,11 |
| Tranh web (batch, vẽ lại 30%) | 7,39 |
| **Cộng web Canopy** | **≈ 10,1** |
| Phần riêng của 48 video (đã trừ phần dùng chung) | ≈ 1 |
| **Trần đề xuất cả web + 48 video** | **15** (dừng khi chạm 80% hoặc lỗi 402) |

## 4. Lời cô Hươu từ Canopy trở đi (chị chốt 14/12/2026)
- Khen và phản hồi luôn đi đôi Anh – Trung: tiếng Anh trước, tiếng Trung sau.
- Tiếng Việt tối đa 30% toàn web, chỉ dùng cho: (1) dạng bài mới (2 lần đầu), (2) dạng đề Starters/YCT lần đầu, (3) ghi chú cầu nối giống/khác và ngữ pháp khó, (4) gợi ý sau 2 lần sai ở chỗ khó. Không dùng tiếng Việt cho khen, đúng, sai thông thường.
- Ước tính: ~400/5.280 lượt lời cô = 7,6%. Script kiểm tự chặn khi vượt 30% toàn web.
- Bộ Anh – Trung: 45 câu khen/đúng/sai/nhắc (có biến thể, ví dụ Great job! 真棒！, Listen again. 再听一遍。), 30 lời dẫn dạng bài, 30 câu hỏi khuôn, 60 câu giới thiệu ngày. Tiếng Trung qua tra từ điển và người duyệt trước khi tạo giọng.

## 5. Cách chạy rẻ nhất
1. Đợt 1 (số đếm chắc): từ, cụm, câu, lời cô của 120 ngày + tranh từ, cụm. Chạy trước 31/12/2026.
2. Đợt 2: truyện U2–U12, big book, truyện anh em, sau khi chị duyệt lời. Nếu sang 2027 thì giọng đợt 2 giá gấp đôi (vẫn dưới 3 USD).
3. Gộp trùng theo (tiếng, giọng, chữ); dùng lại kho giọng; tranh và giọng dùng chung giữa web, 48 video, worksheet.
4. Thử nhỏ trước (1 tờ tranh, ~30 câu giọng), chị duyệt nét và giọng rồi mới chạy cả lô.
