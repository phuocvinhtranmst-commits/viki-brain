---
type: wiki
status: active
tags: [wiki, viki, bao-mat, rieng-tu]
aliases: [bảo mật Viki, quyền riêng tư, 2FA, mã hoá khoá, self-hosted]
created: 2026-12-20
updated: 2026-12-20
source: [[14-bao-mat-tai-khoan]]
---

# Bảo mật và riêng tư

Trang định vị: lập luận "dữ liệu của bạn ở máy bạn" và các lớp bảo vệ, kèm những chỗ phải nói thật.

## Riêng tư
- Không có dịch vụ đám mây Viki, không có tài khoản Viki; nhà phát triển không nhận ghi chú, chat, cài đặt hay thống kê. Không analytics, không crash report, không định danh quảng cáo. [[PRIVACY]]
- Khoá API và token mã hoá trong `settings.json` bằng khoá nằm trên chính máy đó. [[PRIVACY]] [[14-bao-mat-tai-khoan]]
- Viki tự tải về chỉ để báo có bản cập nhật (số phiên bản, changelog, thông báo, danh mục store); không kèm dữ liệu người dùng. [[PRIVACY]]
- Dữ liệu gửi đi khi người dùng dùng tính năng: đến dịch vụ AI hoặc kết nối mà chính họ chọn, theo chính sách của dịch vụ đó. [[PRIVACY]]

## Bảy lớp bảo vệ
1. Tự bắt buộc đăng nhập khi chạy public (localhost thì không ép). 2. Đặt admin sớm và bật 2FA (TOTP). 3. Chống dò mật khẩu (khoá tạm theo IP). 4. Chặn CSRF và DNS-rebinding. 5. Mã hoá khoá bí mật. 6. Token API cho CLI, mặc định không có cái nào, thu hồi được. 7. Chặn công cụ tìm kiếm và bot AI. [[14-bao-mat-tai-khoan]]

## Điều phải nói thật
- Viki chạy bộ não AI với toàn quyền trên máy; để hở Internet không mật khẩu là ai biết địa chỉ cũng điều khiển được máy. [[14-bao-mat-tai-khoan]]
- Server public: ai mở link trước khi có admin sẽ tạo được admin, nên đặt admin ngay. [[14-bao-mat-tai-khoan]]
- Bộ cài Windows chưa ký số, tải bằng trình duyệt lần đầu sẽ bị cảnh báo; macOS bản chưa ký Apple Developer ID. [[QUICKSTART]]
- Tài liệu chữ ký mã: [[code-signing-policy]]

## Mâu thuẫn
- Câu "không chuyển thông tin sang hệ thống khác nếu người dùng không yêu cầu" đúng với Viki, nhưng AI mà người dùng chọn (Claude, ChatGPT...) vẫn nhận nội dung câu hỏi. Khi truyền thông phải viết "dữ liệu lưu trên máy bạn" chứ không viết "không dữ liệu nào rời máy". [[PRIVACY]]
