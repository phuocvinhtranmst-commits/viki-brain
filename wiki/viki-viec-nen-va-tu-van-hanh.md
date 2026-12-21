---
type: wiki
status: active
tags: [wiki, viki, viec-nen, kanban]
aliases: [việc định kỳ, nhắc hẹn, loop, Kanban, AI tự vận hành, webhook, mức quyền full auto suggest]
created: 2026-12-20
updated: 2026-12-20
source: [[08-viec-dinh-ky]]
---

# Việc chạy nền: định kỳ, nhắc hẹn, Kanban

Trang định vị: phần "Viki làm khi bạn không ngồi trước máy". Dùng cho nội dung về tự động hoá.

## Việc định kỳ và nhắc hẹn
- **Loop**: việc lặp theo chu kỳ, tự thức dậy, làm đúng nhiệm vụ, tự kiểm chứng, ghi nhật ký, nhắn kết quả về Telegram. [[08-viec-dinh-ky]]
- **Nhắc hẹn**: theo mốc giờ hoặc cron. Đặt bằng lời trong chat, không phải gõ YAML. [[08-viec-dinh-ky]]
- Tự tạm dừng khi hỏng 3 lần liên tiếp; có webhook cho hệ thống ngoài gọi Viki. [[08-viec-dinh-ky]]
- Chưa đấu Telegram thì Viki không tạo lịch (tránh việc chạy mà không ai nhận kết quả). [[08-viec-dinh-ky]]

## Ba mức quyền của việc lặp
| Mức | Làm được |
|---|---|
| `full` (mặc định) | làm việc thật ra ngoài (đơn hàng, quảng cáo, tin nhắn, đăng bài) không hỏi |
| `auto` | đọc MCP và ghi file nháp; chặn hành động ngoài; có bước tự kiểm tra |
| `suggest` | chỉ đọc và gợi ý |
Nguồn: [[root-CLAUDE]] [[08-viec-dinh-ky]]

## Việc (Kanban)
- Giao một mục tiêu bằng lời, AI tự chuẩn hoá thành đặc tả, chọn worker, nhận việc, chạy; xong báo về đúng nơi đã giao. Không phải Trello kéo thả: trang để quan sát hàng đợi và xử lý ngoại lệ. [[21-viec-kanban]]
- Mặc định điều phối Kanban đang TẮT trên brain mới; muốn tự chạy phải bật "AI tự vận hành" ở trang Việc. [[root-CLAUDE]]
- Viki "tự đính chính" khi lỡ hứa suông (kiểm lời hứa so với việc thật). [[21-viec-kanban]]

## Mâu thuẫn
- Mô tả "tự quyết, tự làm" dễ bị hiểu thành "luôn tự chạy"; thực tế phụ thuộc công tắc Auto của agent và công tắc điều phối Kanban. Khi truyền thông phải nói rõ là người dùng chủ động bật. [[21-viec-kanban]]
