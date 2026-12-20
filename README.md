# IELTS C1 × Sư phạm Anh Studio

Web luyện IELTS C1 và nghiệp vụ sư phạm tiếng Anh cho sinh viên Sư phạm Anh.

- **Tổng quan & lộ trình**: đếm ngược ngày thi, phiên học 4 bước, lộ trình 3 chặng
- **Ôn luyện 4 kỹ năng**: lý thuyết từng dạng bài IELTS và Cambridge C1 (song ngữ), luyện theo dạng, bộ đề theo lộ trình; Speaking Studio, xưởng câu C1, flashcard, đấu trường
- **Học phần chuyên ngành**: 18 học phần Sư phạm tiếng Anh (ngôn ngữ học, phương pháp, kiểm tra đánh giá, văn hóa – văn học), tài liệu song ngữ Anh–Việt có câu ôn và nguồn chuẩn
- **Phòng thi thử**: giao diện IELTS on Computer và Cambridge Digital
- **Phòng giả lập**: đóng vai giáo viên trước tình huống lớp học
- **Hồ sơ của tôi**: IELTS Overall và điểm quy đổi Cambridge, đường tiến độ, sổ lỗi, tài khoản đồng bộ

## Tài khoản (Supabase)

Dữ liệu tài khoản lưu trên dự án Supabase "ôn thi tanlsp". Bảng và quyền bảo mật nằm trong `spa_supabase_setup.sql`
(mỗi người chỉ đọc/ghi được dữ liệu của mình). Khóa trong `index.html` là khóa *publishable*, được phép công khai.

Sau khi bật GitHub Pages, điền địa chỉ trang vào Supabase › Authentication › URL Configuration (Site URL và Redirect URLs)
để link xác nhận email và đặt lại mật khẩu mở đúng trang.

## Nội dung (content/)

- `content/manifest.json` — danh mục đề (thêm đề mới: tạo file trong `content/tests/` rồi khai báo tại đây)
- `content/skills/` — lý thuyết dạng bài IELTS / Cambridge
- `content/courses/catalog.json` — danh mục học phần và chương; chương có nội dung nằm ở `content/courses/<học-phần>/<chương>.json`
- `tools/validate_content.py` — kiểm tra tự động (đánh số câu, đáp án, giới hạn số từ, đáp án điền từ có trong bản ghi/bài đọc, chương song ngữ). **Phải chạy và đạt 0 lỗi trước khi đẩy nội dung mới.**
- `tools/content_src/` — mã nguồn sinh nội dung đợt 1; `balance.py` đảo vị trí đáp án đúng cho đều A/B/C/D.

Mọi đề do nhóm biên soạn viết mới theo đúng định dạng IELTS / Cambridge, không sao chép đề thi thật.
