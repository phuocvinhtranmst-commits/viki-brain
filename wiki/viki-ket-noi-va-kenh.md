---
type: wiki
status: active
tags: [wiki, viki, ket-noi, kenh]
aliases: [MCP, kết nối dịch vụ, Telegram, Zalo, Slack, WhatsApp, Discord, Lark, Messenger, WeChat, Pancake POS, Meta Ads, Facebook Trang]
created: 2026-12-20
updated: 2026-12-20
source: [[09-mcp-va-so-lieu]]
---

# Kết nối dịch vụ và kênh nhắn tin

Trang định vị: hai chiều kết nối. (1) Viki đấu vào công cụ của bạn để đọc số thật và thao tác; (2) bạn nhắn Viki từ điện thoại qua Telegram, Zalo và các kênh khác.

## Kết nối dịch vụ (MCP)
- Chọn dịch vụ, dán API key hoặc quét QR là xong; Viki tự kiểm tra key và đặt tên tài khoản. [[09-mcp-va-so-lieu]]
- Một dịch vụ nhiều tài khoản (3 cửa hàng Pancake, 2 số Zalo chạy song song), bật tắt và phân quyền riêng từng tài khoản. [[09-mcp-va-so-lieu]]
- Phân quyền cứng: Viki chặn thật thao tác vượt quyền (ví dụ tạo đơn khi đang ở mức chỉ đọc). [[09-mcp-va-so-lieu]]
- Dịch vụ nêu trong tài liệu: Pancake POS, Zalo, Webcake Landing, Botcake, quảng cáo Meta/Google/TikTok, lịch, CRM; bộ Google (Lịch, Gmail, Drive, Docs, Sheets, Tasks, Keep) và Composio cài sẵn, còn lại nằm ở Viki Store. [[09-mcp-va-so-lieu]]
- Mọi bộ não dùng chung kho kết nối: đấu một lần, đổi model thoải mái. [[09-mcp-va-so-lieu]]

## Kênh nói chuyện với chính Viki (kênh admin)
| Kênh | Ghi chú |
|---|---|
| Telegram | tạo bot miễn phí, chỉ tài khoản của bạn dùng được; gửi nhận file; tin trạng thái đổi chữ theo tiến trình [[11-telegram]] |
| Zalo Bot | API chính thức, không rủi ro khoá tài khoản; làm được ít hơn Telegram ở bốn chỗ [[26-kenh-zalo-bot]] |
| Zalo cá nhân (MCP) | đăng nhập QR, đọc tìm lịch sử, gửi tin, tag, poll, nhắc hẹn; dùng tài khoản của bạn nên có rủi ro riêng [[12-zalo]] |
| Slack, WhatsApp | từ 0.71.0 [[29-slack-whatsapp]] |
| Discord, Lark/Feishu | từ 0.85.0 [[30-discord-lark]] |
| CLI terminal | gõ `javis "..."`; chỉ là "ống nói", đầu kia phải có máy chủ Viki chạy [[24-cli-terminal]] |

## Facebook
- Nối Fanpage qua nút Đăng nhập Facebook (cần tên miền HTTPS): bot trả lời tin nhắn, trả lời bình luận, đăng bài lên Fanpage (ngay hoặc theo lịch), có Instagram và số liệu bài viết. [[31-messenger]] [[31-messenger-tung-buoc]]
- Plugin Facebook Trang: đăng bài, ảnh, album, video, sửa, xoá, trả lời bình luận là hành động THẬT và công khai. [[20-plugins]]

## Trình duyệt trong dashboard
- Chromium thật trên máy chạy Viki, hiện ngay trong dashboard; đăng nhập rồi lưu phiên (cookie) cho Viki dùng. [[38-trinh-duyet]] [[33-kho-dang-nhap]]
- Theo dõi trang web: canh giá, cụm chữ, thay đổi theo lịch, không tốn token. [[32-theo-doi-trang]]

## Mâu thuẫn
- Zalo cá nhân qua MCP và Zalo Bot khác bản chất (tài khoản thật so với API chính thức). Không viết chung thành "Zalo không rủi ro". [[12-zalo]] [[26-kenh-zalo-bot]]
