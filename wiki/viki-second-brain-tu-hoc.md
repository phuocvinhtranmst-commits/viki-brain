---
type: wiki
status: active
tags: [wiki, viki, second-brain]
aliases: [Second Brain, bộ nhớ dài hạn, wiki, INGEST, đồ thị tri thức, tự học, sao lưu GitHub, đa brain]
created: 2026-12-20
updated: 2026-12-20
source: [[13-second-brain-bo-nho-wiki]]
---

# Second Brain: bộ nhớ, wiki, tự học

Trang định vị: "bộ não ngoài" của Viki, thứ làm Viki nhớ người dùng và ngày càng hiểu hơn. Dùng cho nội dung giải thích vì sao Viki khác chatbot quên sạch sau mỗi phiên.

## Là gì
- Một brain là một thư mục Markdown trên máy hoặc VPS, gồm nguồn thô, wiki, bộ nhớ, agent, workflow, skill. [[13-second-brain-bo-nho-wiki]]
- Có thể tạo nhiều brain trong một Viki (mỗi brain một dự án hoặc một mảng việc) và chọn brain đang làm việc. [[13-second-brain-bo-nho-wiki]]
- Nguyên lý: nguồn thô, qua INGEST, thành wiki tích luỹ; tri thức chưng cất một lần rồi duy trì, không tìm lại từ đầu mỗi câu hỏi. [[root-CLAUDE]]

## Bộ nhớ dài hạn
- Viki ghi sự thật về người dùng và công việc thành các file nhỏ, mỗi file một ý, có chỉ mục `MEMORY.md` nạp trước mỗi câu trả lời. [[root-CLAUDE]]

## Ba kỷ luật chống wiki sai
Trích nguồn trong thân bài; phân biệt mục tiêu và thực tế; giữ mâu thuẫn rõ chứ không ghi đè. [[root-CLAUDE]]

## Tiêu hoá tài liệu (INGEST), hỏi wiki, soát lỗi (LINT)
- Thả file vào nguồn, Viki đọc, tóm tắt, tạo hoặc cập nhật trang wiki, ghi nhật ký. [[13-second-brain-bo-nho-wiki]]
- Hỏi wiki: tìm trước, đọc đúng đoạn sau. LINT chỉ trả danh sách vấn đề, không tự sửa hàng loạt. [[13-second-brain-bo-nho-wiki]]

## Đồ thị tri thức
- Mỗi file là một đốm sáng, mỗi wikilink là một sợi nối; canvas 2D, không cần thư viện ngoài, có timelapse "cuộc đời brain", màu node theo thư mục. [[03-do-thi-tri-thuc]]
- Hình ảnh trực quan, rất hợp làm video demo. (ảnh minh hoạ: sources/viki-assets/screenshots/graph.jpg)

## Tự học
- Sau vài lượt chat, Viki mở tiến trình học riêng đọc lại hội thoại, rút ký ức, đúc wiki và kỹ năng; có cửa lọc, trần chống tốn hạn mức, hoàn tác được. [[22-tu-hoc]]
- "Curator" bảo trì định kỳ, không xoá gì. [[22-tu-hoc]]

## Ghi chú sống kiểu Obsidian
- Checkbox `- [ ]` bấm được và tự lưu; khối ```dataview chạy thật trong dashboard. [[19-task-va-dataview]]

## Sao lưu và đồng bộ nhiều máy
- Đồng bộ hai chiều toàn bộ brain với một repo GitHub riêng tư; khôi phục khi mất máy; chỉ đồng bộ thông tin, không đồng bộ media. [[18-sao-luu-github]]

## Quản lý tệp
- Trang Tệp tin: duyệt, tìm theo tên hoặc nội dung, sửa .md ngay trên trình duyệt, tải lên xuống, tải cả thư mục .zip. [[05-quan-ly-tep-tin]]
