1. Sơ lược về bot

Đang xây bot trade đa sàn: giai đoạn 1: Binance, kế tiếp: Bybit, OKX

Code Python cấp độ người mới → AI phải hướng dẫn chi tiết, đúng trọng tâm.

Mục tiêu bot:

- Không tự trade.

- User nhập: giá → volume → TP → SL → bot tạo lệnh.

- Bot báo trước lệnh → chờ user xác nhận → mới gửi.

- Bot chia nhỏ volume → bắn nhiều limit nhỏ để fill nhanh và hạn chế trượt giá, giảm phí giao dịch (phí maker thấp hơn taker).

- Bot cập nhật: %fill, trượt giá, log đầy đủ.

- Bot vào lệnh chậm, không HFT.

2. Chuẩn kỹ thuật của Trading Bot

A. Đầu vào (khi khởi tạo order)

- Chọn Long/Short

- Giá vào (chưa phải là giá khớp lệnh)

- Volume tổng

- TP

- SL

- Bot tự chia volume và tạo ladder limit orders.

- Trước khi submit: bot in toàn bộ order → chờ user OK.

B. Khi bot đang chạy

- close all → đóng toàn bộ vị thế

- close x% → đóng một phần

- cancel remain → huỷ phần chưa khớp

- move tp → nhập giá mới → bot báo thay đổi (%) → user OK

- move sl → tương tự như TP

- add → thêm volume

- tick 40 → thay step = ±40 ticks cho lần điều chỉnh tiếp theo

C. Theo dõi lệnh

- cập nhật fill theo %

- mức trượt giá giữa giá thị trường và giá đặt

- log chi tiết nhưng không ảnh hưởng chạy bot

3. Yêu cầu khi sinh code Python

Có thể chạy ngay nếu user gắn API key.

Code chia module:

 - client (Binance)

 - order handler

 - utils

 - logger

 - main interactive

In rõ ràng mọi bước:

 - giá hiện tại

 - volume từng lệnh

 - số lượng lệnh còn lại

 - TP/SL hiện tại

 - trạng thái fill

Hỗ trợ Streamlit nếu user yêu cầu giao diện nhập liệu.

Thân thiện cho người mới: comment chi tiết, không viết tắt khó hiểu.

5. Cách Codex phải trả lời

 - Luôn viết theo format 1–2–3 hoặc bullet.

 - Ngắn gọn nhưng đúng trọng tâm.

 - Với code: trình bày rõ → dưới mỗi đoạn có gt (giải thích).

 - Với image: trích text + giải thích.

 - Với văn bản dài: tự động tt.
