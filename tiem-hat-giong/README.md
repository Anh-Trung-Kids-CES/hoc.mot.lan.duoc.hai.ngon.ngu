# Tiệm hạt giống của con (bản mẫu)

Trò chơi hai phần cho phụ huynh có con 4 đến 10 tuổi (CES Vietnam).
- Phần 1 · Quizz: một ngày mở tiệm hạt giống, ba mẹ nhận ra khí chất và thói quen học của con.
- Phần 2 · Game: ba mẹ thử đổi môi trường và thói quen đồng hành trong số ô giờ có hạn, rồi tua nhanh 6 tháng để so hai chậu cây (giữ nguyên và sau khi đổi).

## Cấu trúc
- `index.html`: toàn bộ trò chơi, một file. Chưa có máy chủ nên tài khoản chỉ lưu trong trình duyệt.

## Xem nhanh toàn bộ nội dung
Thêm `#xem-truoc` vào cuối link, hoặc bấm "Xem trước toàn bộ, không cần đăng nhập" ở khung đứt nét phía trên. Mọi màn dùng dữ liệu mẫu, không lưu, không gửi gì.

## Trước khi chạy thật (sửa trong `CONFIG` ở đầu phần script)
- `ENDPOINT`: địa chỉ Apps Script nhận dữ liệu. Để trống là bản xem thử.
- `ZALO_URL`, `PRIVACY_CONTACT`, `RETENTION`, `EXTRA_RUN_FEE`: link Zalo, đầu mối xin xoá dữ liệu, thời hạn lưu, phí mở thêm lượt.
- Câu đồng ý dùng dữ liệu của trẻ em cần rà pháp lý trước khi chạy thật.

Luật chia nhóm, các mốc 1, 3, 6 tháng, số ô giờ và hình chậu cây do người soạn tự viết, chưa kiểm định. Đây là gợi ý để ba mẹ quan sát, không phải dự đoán về con.
