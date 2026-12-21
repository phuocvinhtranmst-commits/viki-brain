---
type: wiki
status: active
tags: [wiki, viki, agent, skill, workflow, plugin]
aliases: [trợ lý chuyên biệt, team agent, viki store, tạo agent bằng lời, hook]
created: 2026-12-20
updated: 2026-12-20
source: [[07-agents-va-workflows]]
---

# Agent, Skill, Workflow, Plugin: mở rộng năng lực

Trang định vị: bốn cách "dạy" Viki làm thêm việc. Dùng để giải thích Viki là đội ngũ AI chứ không chỉ một khung chat.

## Bốn loại, phân biệt
| Loại | Là gì |
|---|---|
| **Skill** | Hướng dẫn đóng gói (`SKILL.md`) để làm đúng một loại việc; Viki tự lấy ra khi câu nói khớp mô tả. [[06-skills]] |
| **Agent** | "Nhân viên AI" vai trò cố định: tên, vai trò, system prompt, danh sách skill, model riêng, bộ nhớ riêng. [[07-agents-va-workflows]] |
| **Workflow** | Chuỗi bước qua nhiều agent, ví dụ nghiên cứu, viết, kiểm chứng, chạy một phát ra kết quả. [[07-agents-va-workflows]] |
| **Plugin** | Thư mục Python thêm công cụ native mà mọi engine gọi được; khác skill (kiến thức) ở chỗ có mã chạy thật. [[20-plugins]] |

## Điểm đáng nói
- Tạo agent, workflow, skill bằng lời trong chat, khỏi viết file tay. [[07-agents-va-workflows]] [[06-skills]]
- Mỗi agent chọn model từ mọi nhà đã kết nối; nhà lỗi thì Viki tự lùi sang bộ não khác. [[07-agents-va-workflows]]
- Xuất nhập agent, skill, workflow, cả một Team để chia sẻ; Team có bước chờ duyệt, mục tiêu phòng ban, nghiệm thu sản phẩm, giao việc từ chat. [[07-agents-va-workflows]]
- Viki Store: kho gói mở rộng (đa số dịch vụ nằm ở đây, không đi kèm app). [[09-mcp-va-so-lieu]]
- Công tắc "Auto" từng agent: bật thì agent tự lập mục tiêu, làm tiếp ở nền, dùng mọi công cụ đã kết nối và báo lại; tắt thì vẫn chat và nhận việc như thường. (thực tế quan sát trên giao diện và chuỗi mô tả i18n, 2026-12-20)

## Plugin đi kèm (nhãn "Có sẵn")
Ngày giờ VN, đặt việc định kỳ, giao việc Kanban, quản lý nhóm chat, đấu thêm MCP, tạo ảnh ChatGPT, đọc YouTube, Meta Ads (chỉ đọc), Facebook Trang (đọc, đăng bài, ảnh, album, video, trả lời bình luận), nhật ký dùng tool (mặc định tắt). [[20-plugins]]
- Plugin tự cài từ chat luôn ở trạng thái tắt; người dùng tự bật vì nó chạy Python thật trên máy. [[root-CLAUDE]]

## Skill hệ thống đi kèm mọi brain
javis-builder (tạo năng lực), ingest-source, query-wiki, lint-wiki, notes, html-to-webcake, security-audit. [[root-CLAUDE]]

## Mâu thuẫn
- Tài liệu skill cũ nói trần 20 skill cho router; số skill thực tế hiển thị trên giao diện có thể khác. Cần xác minh trước khi nêu con số cụ thể. [[06-skills]]
