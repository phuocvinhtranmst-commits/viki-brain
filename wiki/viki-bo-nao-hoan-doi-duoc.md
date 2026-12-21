---
type: wiki
status: active
tags: [wiki, viki, models]
aliases: [swappable brain, đổi model, engine, nhà cung cấp AI, Claude Code, Codex, Grok, Antigravity, OpenRouter, Gemini, Groq, DeepSeek, Ollama]
created: 2026-12-20
updated: 2026-12-20
source: [[10-models-va-engine]]
---

# Bộ não hoán đổi được (11 nhà cung cấp AI)

Trang này nói về điểm khác biệt cốt lõi của Viki: chọn và đổi "bộ não" AI mà không mất chức năng. Dùng khi cần giải thích Viki khác một chatbot đơn lẻ ở đâu.

## Cách hoạt động
- Các nhà cung cấp đã kết nối xếp trong khối **Thứ tự dùng**: thẻ trên cùng là **MAIN**, các thẻ sau là **Dự phòng 1, 2...**; hết lượt thì chat tự chuyển xuống thẻ sau. [[10-models-va-engine]]
- Mỗi nhà có mức "suy nghĩ" riêng, và có thể chọn model rẻ cho việc chạy nền. [[10-models-va-engine]]
- Đổi model giữa chừng một cuộc trò chuyện được. [[04-phien-hoi-thoai]]
- Mọi bộ não dùng chung một bộ công cụ qua "hub" của Viki: gọi dịch vụ đã kết nối, đọc ghi file trong brain, chạy skill, giao việc nền, tạo agent, workflow, nhắc hẹn. [[root-CLAUDE]]

## Danh sách nhà cung cấp
| Nhà | Cách kết nối |
|---|---|
| Claude Code | đăng nhập gói Claude hoặc token dài hạn (không cần key) |
| ChatGPT (qua Codex) | đăng nhập gói ChatGPT bằng device code |
| xAI Grok Build CLI | đăng nhập ngay trên trang Models, dùng gói SuperGrok hoặc X Premium+ |
| Google Antigravity CLI | gõ `agy` một lần trong terminal |
| OpenRouter, Anthropic API, OpenAI API, Google Gemini API, Groq, DeepSeek, Ollama Cloud | dán API key |
Nguồn bảng: [[10-models-va-engine]]

## Khác biệt thật giữa các nhóm (nói đúng, đừng thổi phồng)
- Ba engine CLI (Claude Code, Codex, Grok Build) có sẵn lệnh máy, web, tác vụ song song và nối lại phiên cũ. Bảy engine API có shell và web qua công cụ của Viki nhưng thiếu tác vụ song song và nối lại phiên. [[root-CLAUDE]]
- Viki trả lời "đang chạy engine và model nào" bằng engine thật, không mặc định nói là Claude. [[root-CLAUDE]]
- Gemini CLI đã bị gỡ từ bản 0.50.0 vì Google cắt các gói cá nhân ngày 2026-06-18; với Gemini dùng Antigravity CLI, OpenRouter hoặc Gemini API. [[root-CLAUDE]]

## Lưu ý thông điệp (rủi ro cần nói thẳng)
- Chạy nền 24/7 trên gói thuê bao cá nhân (Claude Pro/Ultra, Antigravity) có rủi ro bị khoá tài khoản theo chính sách của nhà cung cấp; một người dùng Viki đã gặp. Khuyên dùng API key cho việc chạy nền nặng hoặc bot khách hàng. [[root-CLAUDE]]
- Vì vậy KHÔNG quảng cáo "chạy 24/7 miễn phí bằng gói thuê bao".

## Mâu thuẫn
- Tiêu đề mục ghi "Mười provider có sẵn" nhưng bảng liệt kê 11 dòng; README hệ thống ghi "eleven brains". Dùng con số **11**. [[10-models-va-engine]] [[root-CLAUDE]]
- docs/README liệt kê 9 nhà trong mô tả trang Models (chưa kể Grok, DeepSeek). Tài liệu chưa đồng bộ. [[README]]
