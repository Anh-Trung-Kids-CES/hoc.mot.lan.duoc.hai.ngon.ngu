# Tiệm hạt giống của con (bản mẫu)

Trò chơi hai phần cho phụ huynh có con 4 đến 10 tuổi (CES Vietnam).
- Phần 1 · Quizz: một ngày mở tiệm hạt giống, ba mẹ nhận ra khí chất và thói quen học của con.
- Phần 2 · Game phố nhà bé: một mùa 6 tháng gồm 12 tình huống (mỗi hai tuần một lần, tuần 1 đến tuần 23). Mỗi lần có một việc của bé ghé phố, ba mẹ chọn 1 trong 3 cách đồng hành, cây của bé phản ứng ngay, mặt trời và tuần trôi sang tình huống sau. Mỗi lựa chọn được xếp một trong ba mức theo mức độ khớp với con người bé mà ba mẹ đã mô tả ở Phần 1: "Rất phù hợp với bé" (2 hạt), "Cần thử và quan sát thêm" (1 hạt), "Cần cân nhắc" (0 hạt). Cuối mùa có sổ: số "hạt hợp với bé" trên 24, giai đoạn của cây, ba thanh nét (nhịp năng lượng, độ nhạy cảm xúc, tự điều khiển và tập trung), danh sách 12 tình huống kèm gợi ý "phù hợp hơn". Nét nào có từ 2 tình huống ở mức "Cần cân nhắc" thì sổ ghi "Quan sát kĩ xem có cần tạm dừng không" (chỉ xảy ra với nét mà bé ở một đầu, vì bé ở mức giữa chỉ lệch tối đa một bậc). Chơi lại được; Phần 1 miễn phí, Phần 2 có 2 mùa miễn phí.

## Cấu trúc
- `index.html`: toàn bộ trò chơi, một file. Chưa có máy chủ nên tài khoản chỉ lưu trong trình duyệt.

## Xem nhanh toàn bộ nội dung
Thêm `#xem-truoc` vào cuối link, hoặc bấm "Xem trước toàn bộ, không cần đăng nhập" ở khung đứt nét phía trên. Mọi màn dùng dữ liệu mẫu, không lưu, không gửi gì.

Muốn chơi thử thẳng Phần 2 (không đăng nhập, không làm quizz): thêm `#phan-2` vào cuối link. Bé mẫu là bé Nấm; chơi trọn một mùa 6 tháng rồi xem sổ cuối mùa, không lưu và không gửi gì.

## Trước khi chạy thật (sửa trong `CONFIG` ở đầu phần script)
- `ENDPOINT`: địa chỉ Apps Script nhận dữ liệu. Để trống là bản xem thử.
- `ZALO_URL`, `PRIVACY_CONTACT`, `RETENTION`, `EXTRA_RUN_FEE`: link Zalo, đầu mối xin xoá dữ liệu, thời hạn lưu, phí mở thêm lượt.
- Câu đồng ý dùng dữ liệu của trẻ em cần rà pháp lý trước khi chạy thật.

## Dữ liệu gửi đi (nếu bật `ENDPOINT`)
Mỗi dòng có 62 cột. Phần 2 thêm 5 cột cuối: `game_diem`, `game_hop_E`, `game_hop_N`, `game_hop_C`, `game_lech`. Nếu làm Google Sheet cho sale thì hàng tiêu đề phải khớp 62 cột này. Phiên bản luật: `game3-2026-12-15`.

## Giới hạn
Luật chia nhóm, 12 tình huống, cách xếp mức "hợp với bé" (so lựa chọn của ba mẹ với mức khí chất ba mẹ đã mô tả ở Phần 1), các ngưỡng giai đoạn của cây và hình cây do người soạn tự viết, chưa kiểm định. Mức "hợp với bé" chỉ là tương đối với những gì ba mẹ nói ở Phần 1; đây không phải điểm chấm ba mẹ hay con, cũng không phải dự đoán về con. Chơi lại có thể đoán ra lựa chọn "hợp" hơn; đây là hạn chế đã biết.
