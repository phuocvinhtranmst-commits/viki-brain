---
type: wiki
status: active
tags: [wiki, viki, tong-quan]
aliases: [Viki là gì, VIKI OS, Viki by King AI, Javis OS, giới thiệu Viki]
created: 2026-12-20
updated: 2026-12-20
source: [[root-README]]
---

# Viki: tổng quan sản phẩm

Trang định vị: Viki là gì, dành cho ai, gồm những mảng chức năng nào. Đọc trang này trước khi làm bất kỳ nội dung truyền thông nào về Viki.

## Viki là gì
- **VIKI (by King AI)** là không gian làm việc "đội ngũ AI + Second Brain" tự lưu trữ (self-hosted): chạy trên máy cá nhân hoặc VPS của người dùng. [[root-README]]
- Viki là "lớp điều hành AI": người dùng đấu vào một "bộ não" AI (nhà cung cấp) mà họ chọn, và đổi được bất cứ lúc nào, chức năng của Viki không đổi theo model. [[01-bat-dau-thiet-lap]]
- Viki không bị khoá vào một nhà cung cấp AI nào; bộ cài chọn sẵn Claude Code vì đó là lựa chọn được khuyên dùng. [[01-bat-dau-thiet-lap]]
- Dữ liệu (ghi chú, bộ nhớ, wiki, lịch sử chat, khoá API) nằm trên máy của người dùng; không có dịch vụ đám mây hay tài khoản Viki. [[PRIVACY]]

## Năm nhóm chức năng (thanh điều hướng 19 trang, 5 nhóm)
Bộ não, Năng lực, Việc, Kết nối, Hệ thống. [[README]]
1. **Trò chuyện và giọng nói**, tạo ảnh, tóm tắt video YouTube: [[viki-tro-chuyen-giong-noi-anh]]
2. **Bộ não hoán đổi được** (11 nhà cung cấp AI): [[viki-bo-nao-hoan-doi-duoc]]
3. **Second Brain**: bộ nhớ, wiki, đồ thị tri thức, tự học, sao lưu GitHub: [[viki-second-brain-tu-hoc]]
4. **Agent, Skill, Workflow, Plugin**: [[viki-agent-skill-workflow-plugin]]
5. **Việc chạy nền**: việc định kỳ, nhắc hẹn, Kanban: [[viki-viec-nen-va-tu-van-hanh]]
6. **Kết nối dịch vụ và kênh nhắn tin**: [[viki-ket-noi-va-kenh]]
7. **Chatbot chăm khách**: [[viki-chatbot-khach-hang]]
8. **Bảo mật và riêng tư**: [[viki-bao-mat-va-rieng-tu]]
9. **Cài đặt, vận hành, tiết kiệm token**: [[viki-cai-dat-va-van-hanh]]

## Ai dùng (đối tượng gợi ý, suy ra từ tài liệu)
- Chủ doanh nghiệp nhỏ muốn một trợ lý đọc số liệu thật (POS, quảng cáo, Zalo) và làm việc thay mình. [[09-mcp-va-so-lieu]]
- Người làm nội dung, marketing cần agent chuyên viết, nghiên cứu, kiểm chứng nối thành dây chuyền. [[07-agents-va-workflows]]
- Người muốn bot trả lời khách trên Zalo, Telegram, Messenger mà vẫn tiếp quản được khi cần người thật. [[25-chatbot]]
- Người coi trọng quyền riêng tư và muốn dữ liệu nằm trên máy của mình. [[PRIVACY]]

## Nguồn gốc và giấy phép (BẮT BUỘC đọc trước khi truyền thông)
- Giấy phép MIT. Bản quyền: "Original work" của Nguyễn Minh Quý (blogminhquy), phần chỉnh sửa và thương hiệu Viki của King AI. [[root-README]] [[root-NOTICE]]
- NOTICE ghi rõ Viki "includes and builds upon" phần mềm gốc tên **Javis OS**. [[root-NOTICE]]
- Hệ quả khi truyền thông: không nên giới thiệu như thể sản phẩm hoàn toàn do King AI tự làm từ đầu; nên giữ nguyên thông báo bản quyền khi phân phối.

## Mâu thuẫn
- Cổng mặc định: README gốc nói Viki chạy ở cổng **7778** (tránh đụng "Viki OS" cổng 7777) [[root-README]]; hầu hết tài liệu hướng dẫn ghi **7777** [[09-mcp-va-so-lieu]]. Máy thực tế của chủ brain đang chạy cổng 7778 (thực tế tính đến 2026-12-20).
- Tên: tài liệu và công cụ vẫn còn nhiều chỗ ghi "Javis" (lệnh CLI `javis`, thư mục `JavisOS`, tên công cụ `javis_*`) trong khi giao diện hiển thị "Viki". [[24-cli-terminal]] [[PRIVACY]]
- Phiên bản đang xét: 0.712.6 (phát hành 2026-12-10). [[root-CHANGELOG]]
