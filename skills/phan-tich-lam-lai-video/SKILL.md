---
name: phan-tich-lam-lai-video
group: Video
description: >-
  Quy trình từ link video đến video mới của Viki: tải video tham khảo (Facebook, TikTok), phân tích hook, nhịp, bố cục, lấy lời thoại,
  rồi viết kịch bản mới bằng nội dung thật của Viki và dựng bằng explainer-video với giọng đọc edge-tts.
  Dùng khi người dùng đưa link video và nói phân tích video này, làm video giống thế này nhưng cho Viki, học cấu trúc video đối thủ.
  Chỉ học cấu trúc, không sao chép hình ảnh, lời thoại hay nhạc của người khác.
---

# phan-tich-lam-lai-video

Quy trình 5 bước. Mỗi bước dùng skill có sẵn; skill này chỉ nối chúng lại và thêm bước phân tích.

## Quy tắc cứng
- Video của người khác chỉ để **học cấu trúc** (hook, nhịp, thứ tự ý, lời kêu gọi). Video mới phải có kịch bản, hình và giọng hoàn toàn mới. Không dùng lại hình, lời, nhạc, logo của họ.
- Nội dung nói về Viki phải bám wiki của brain Viki (`wiki/viki-*.md`) và danh sách "Điều KHÔNG nói" ở `viki-thong-diep-truyen-thong`. Không bịa số liệu.
- Chỉ tải từng link người dùng đưa. Cookie hoặc đăng nhập trình duyệt chỉ dùng khi người dùng đồng ý.
- Kịch bản và video là bản nháp: người dùng duyệt rồi mới đăng. Không tự đăng.
- Không dùng ký tự em dash trong chữ hiển thị trong video.

## Bước 1: Tải về (chỉ để phân tích)
Dùng skill `facebook-video-download` hoặc `tiktok-video-download`, lưu vào `C:\Users\admin\Downloads\video-tai-ve`. Facebook thường chặn tải tự động: nếu lỗi thì báo người dùng, thử `--browser chrome` chỉ khi họ đồng ý.

## Bước 2: Phân tích
```
python "<thư mục skill>\scripts\analyze.py" "<file video>" --every 3 --model base --lang vi
```
Ra thư mục `<tên video>_phan-tich` gồm `info.json`, `frames/`, `contact.jpg`, `loi-thoai.txt|srt|json`. Máy 8 GB RAM, không GPU: dùng `base` hoặc `small`; `large-v3` rất chậm. Lần đầu có thể tải model whisper (cần Internet).

Lưu ý: whisper hay nghe sai tên riêng (ví dụ nghe "Viki" thành "VT"), nên đối chiếu với hình và sửa tay trước khi trích lời.

Mở `contact.jpg` và vài ảnh trong `frames/` để xem hình thật; đọc `loi-thoai.txt`. Không đoán nội dung nếu chưa xem.

## Bước 3: Viết bản phân tích (lưu vào brain, không đưa video vào wiki)
Ghi vào `wiki/phan-tich-video-<tên-ngắn>.md`, có link nguồn và ngày:
- Hook 3 giây đầu: hình gì, câu gì.
- Cấu trúc theo mốc giây: vấn đề, giải pháp, bằng chứng, kêu gọi.
- Nhịp cắt, kiểu chữ, màu, nhạc (mô tả, không chép).
- Người xem mục tiêu và lời hứa của video.
- Điểm yếu có thể làm tốt hơn.
- Ghi rõ phần nào là quan sát, phần nào là suy đoán.

## Bước 4: Viết kịch bản mới của Viki
- Chọn 1 ý từ wiki Viki (ví dụ bộ não đổi được, bot chăm khách, dữ liệu ở máy bạn).
- Dùng lại KHUNG (hook, 3 ý, kêu gọi), thay nội dung, hình và lời.
- Kịch bản gồm: thời lượng, từng cảnh (hình, chữ trên màn, lời đọc), nguồn wiki cho từng khẳng định.
- Đưa người dùng duyệt trước khi dựng.

## Bước 5: Dựng
- Giọng đọc: skill `giong-doc-edge-tts` (vi-VN-HoaiMyNeural hoặc NamMinhNeural), xuất mp3 và srt.
- Hình: skill `explainer-video` (9:16 cho TikTok, Reels, Shorts; 16:9 cho YouTube), chạy `readcheck.mjs` trước khi render.
- Ghép, chỉnh âm lượng, xuất MP4 bằng ffmpeg vào `outputs/` của brain hoặc thư mục dự án.
- Báo đường dẫn file và nêu phần chưa kiểm (ví dụ chưa nghe lại giọng đọc).
