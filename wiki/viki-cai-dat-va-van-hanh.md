---
type: wiki
status: active
tags: [wiki, viki, cai-dat, van-hanh]
aliases: [cài Viki, VPS, Hostinger, Docker, tên miền, tiết kiệm token, mức dùng, cập nhật, .env]
created: 2026-12-20
updated: 2026-12-20
source: [[QUICKSTART]]
---

# Cài đặt, vận hành, chi phí token

Trang định vị: người mới cài Viki thế nào, chạy ở đâu, tốn gì. Dùng cho nội dung hướng dẫn.

## Cách cài
- **Windows 10/11:** tải bộ cài `.exe` hoặc dán một dòng PowerShell (cách này không bị màn hình cảnh báo); bộ cài tự kiểm tra và cài phần thiếu (Git, Python, Node, bộ não AI). [[QUICKSTART]]
- **macOS 11+:** một dòng lệnh Terminal hoặc tải zip kéo vào Applications. [[QUICKSTART]]
- **VPS Hostinger (Docker Manager):** cài một cú bấm; cũng có Docker compose cho máy chủ khác. [[QUICKSTART]] [[DEPLOY]]
- Dữ liệu nằm ở thư mục người dùng, gỡ app không xoá dữ liệu. [[QUICKSTART]]
- Lần đầu: tạo admin, chọn nhà cung cấp AI làm bộ não, chọn model, kiểm tra trạng thái ở trang Cài đặt. [[01-bat-dau-thiet-lap]]
- Nút **Cập nhật** trong app; Viki không tự cập nhật bản thân, chỉ cập nhật công cụ CLI AI mỗi ngày (tắt được). [[PRIVACY]]

## Truy cập từ xa và thương hiệu
- Trỏ tên miền riêng, HTTPS tự cấp qua Caddy (On-Demand TLS); đổi logo avatar, theme CSS riêng. [[15-thuong-hieu-ten-mien]]

## Chi phí và tiết kiệm token
- Trang **Mức dùng** tự đo token vào ra theo ngày, theo nhà cung cấp, theo nguồn, kể cả phần Viki chạy nền. [[23-muc-dung-token]]
- Ba chế độ: Tắt (đầy đủ), Tối ưu (chỉ gửi phần liên quan), Siêu tiết kiệm (mặc định từ 0.24.7, thêm đường tắt cho câu đơn giản). Phần trăm tiết kiệm là ước lượng đo trên chính brain của người dùng, không phải số quảng cáo. [[23-muc-dung-token]]
- Bản thân Viki miễn phí (MIT); chi phí đến từ gói hoặc key AI người dùng chọn và VPS nếu thuê. (suy ra từ tài liệu, cần xác minh nếu có gói thương mại riêng của King AI)

## Terminal và code
- Terminal thật (pseudo-terminal của hệ điều hành) mở ngay trong dashboard, nhiều tab. [[27-tab-code-terminal]]
- Viki CLI: `javis "..."` từ terminal, dùng token API tự tạo. [[24-cli-terminal]]
- GitHub trong chat: gắn repo, Viki kiểm tra, đẩy, mở PR, theo dõi CI, sửa khi đỏ, merge khi xanh. [[34-github-trong-chat]]

## Khắc phục sự cố
Hai thao tác cứu hộ hay dùng: khởi động lại server và Ctrl+Shift+R. [[17-khac-phuc-su-co]]

## Mâu thuẫn
- Cổng 7777 (tài liệu) so với 7778 (README Viki). Xem [[viki-tong-quan]].
- Liên kết tải trong QUICKSTART trỏ về hạ tầng `javisos.com` của dự án gốc, không phải tên miền King AI. Cần xác minh nguồn tải chính thức trước khi đưa link vào bài đăng. [[QUICKSTART]]
