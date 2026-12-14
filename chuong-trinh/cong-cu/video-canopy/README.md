# Video CES khoá Canopy (48 video)

Mỗi buổi học của Unit 1–12 có một video, mã C01–C48. Cả 48 video đều làm lại theo chuẩn Anh – Trung, kể cả bài đã có cặp video Anh – Trung khớp trên YouTube (video gốc vẫn nhúng làm tham khảo).

## Chuẩn video (chị Duyên chốt 14/12/2026)
- Thứ tự: Phần 1 Từ → Phần 2 Cụm từ → Phần 3 Câu hoặc Truyện.
- Mỗi mục: hiện tranh và chữ tiếng Anh, đọc tiếng Anh 1 lần; hiện chữ Hán + pinyin, đọc tiếng Trung 2 lần.
- Giọng: Gemini Flash TTS. Lời dẫn dùng một giọng Anh và một giọng Trung cố định cho cả 48 video. Trong truyện, mỗi nhân vật giữ một giọng cố định (lấy theo bảng giọng nhân vật Anh – Trung – Kids).
- Mỗi video đi kèm: worksheet theo khuôn A–I của folder mẫu, và audio nghe ngấm (Anh 1 lần, Trung 2 lần).
- Tên file: `Cxx - Chủ đề - Tên - B`.

## Giọng đọc (chị Duyên chốt 14/12/2026, thay cho Gemini Flash TTS)
- Tiếng Trung đi trước: lấy giọng người đọc thật, cắt từ nguồn có sẵn (video Lingo Cub/CES, Little Fox Chinese, 碰碰狐, Mr Sun Mandarin…) bằng skill cắt giọng thật; nội dung từ, cụm, câu bám theo đúng lời nguồn đọc.
- Tiếng Anh đi theo câu Trung đã cắt được.
- Mục không có giọng Trung thật (7 video C04, C07, C11, C14, C30, C47, C48; 9 truyện CES; từ lẻ): dùng Gemini Flash TTS như các khoá trước (giữ giọng nhân vật cũ), kiểm thanh điệu bằng nhận dạng giọng nói và tạo lại câu sai. Azure Speech chỉ dùng dự phòng cho từ nào Gemini đọc sai mãi (chị chốt 14/12).
- Giọng dẫn Anh, giọng dẫn Trung và giọng từng nhân vật giữ cố định cho cả 48 video.

## Tệp
- `canopy_video_manifest.json`: 48 video, mỗi video có `items` (phan = tu / cum / cau / truyen; en, zh, py; truyện có thêm `tranh`). Nhóm nguồn: A cặp khớp, B lệch nội dung, C thiếu một thứ tiếng, D không có video.
- `stories.py`: 9 truyện CES (C06, C07, C14, C30, C35, C40, C44, C47, C48), đã qua người duyệt tiếng Trung.
- `build_manifest.py`: dựng lại manifest từ bảng "Video CES cần làm" (sheet48.json) + stories.py; pinyin bằng `../pinyin_chuan.py`.

## Quy mô và dự toán (ước tính, kiểm lại giá Gemini trước khi chạy)
- 858 mục đọc; 191 từ, 227 cụm từ khác nhau, 285 câu/dòng truyện.
- Âm thanh: mỗi mục tạo 1 bản Anh + 1 bản Trung (bản Trung phát lại 2 lần, không tạo lại), khoảng 56 phút audio.
- Tranh: khoảng 700 tranh. Tranh từ dùng chung giữa các video; vẽ theo lưới 3×3 rồi cắt (Gem_PreB_cut_grid.py) → khoảng 80 lượt gọi.
- Tổng ước tính dưới 10 USD. Chỉ chạy key sau khi kế hoạch được chốt.

## Trạng thái
- Nội dung 48 video: xong, đã duyệt tiếng Trung (11 lỗi bắt buộc và phần lớn góp ý đã sửa, 14/12).
- Chờ: chị duyệt 9 truyện CES; key Gemini để tạo giọng và tranh.
