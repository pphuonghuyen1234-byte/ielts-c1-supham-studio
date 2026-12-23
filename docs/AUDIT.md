# C1 STUDIO — Audit trước khi redesign (23/12/2026)

## Công nghệ
- Một trang `index.html` (HTML + CSS + JS thuần, không framework, không bước build). Vercel phục vụ tĩnh, tự triển khai khi đẩy lên `main`.
- Nội dung JSON trong `content/` (đề thi, lý thuyết dạng bài, học phần, cẩm nang), tải bằng `getJSON()`.
- Âm thanh Listening tạo sẵn: `audio/listening/<hash>.mp3` + `index.json` (GitHub Actions `listening-audio.yml`, edge-tts).
- Supabase (dự án "ôn thi tanlsp"): đăng nhập email, bảng `spa_profiles`, `spa_progress` (đồng bộ tiến độ), `spa_admins` + hàm `spa_admin_users()` (trang quản trị), `spa_ai_usage` + Edge Function `spa-ai-grade` (AI chấm Viết/Nói, 10 lượt/ngày).
- GitHub Actions: `gemini-daily.yml` (Gemini/OpenRouter tạo đề và chương mỗi ngày), `listening-audio.yml`.
- Dữ liệu người dùng: `localStorage` khóa `ielts_c1_redesigned_v2` + sao lưu tự động 5 bản (`_autobackup`) + đồng bộ đám mây khi đăng nhập.

## Điều hướng (switchTab)
dashboard · practice · courses · exam · simulator · profile · admin (chỉ quản trị viên). Trang giới thiệu `#gate` và thiết lập lộ trình `#ob-shell` chạy trước khi vào app.

## Danh sách chức năng phải giữ
1. **Tổng quan:** mục tiêu & ngày thi, đếm ngược, phút học hôm nay, mức làm chủ, nút học tiếp, lộ trình 3 chặng có việc đánh dấu, đồng hồ học 4 bước (20/60/90 phút).
2. **Đo trình độ:** bài kiểm tra 4 kỹ năng (placement), nhập chứng chỉ → CEFR, lịch sử band.
3. **Ôn luyện:**
   - Lý thuyết theo kỳ thi (IELTS/Cambridge) × kỹ năng × dạng bài, song ngữ EN/VI, luyện theo dạng.
   - Bộ đề: bộ tổng + đề lẻ theo kỹ năng, chế độ thi thật, hẹn giờ, tự nộp, chấm điểm, band, cập nhật hồ sơ.
   - Listening: mp3 thật, dự phòng giọng trình duyệt; giới hạn số lần nghe ở chế độ thi.
   - Writing: đếm từ, bài mẫu, tự chấm theo tiêu chí, AI chấm.
   - Speaking: ghi âm từng phần, đồng hồ Part 2, tự chấm, AI chấm từ bản ghi.
   - Studio Nói & Viết: xưởng nâng cấp câu, câu hỏi phản xạ, ghi âm + Speech-to-Text + phân tích độ trôi chảy, checklist band 7.5+.
   - Ôn nhanh: flashcard SM-2 (`srsDue`, `masteredCards`), quiz nhanh (`quizBest`).
   - Cẩm nang chiến lược (IELTS Reading/Writing, TOEIC).
4. **Học phần chuyên ngành:** 4 nhóm, 18 học phần, chương song ngữ + câu ôn, tiến độ chương (`courseProgress`), cẩm nang TESOL 6 chủ đề (`guideDone`).
5. **Phòng thi thử:** thi trọn đề IELTS / C1 Advanced liên tục 4 phần, lịch sử thi (`mockHistory`).
6. **Phòng giả lập:** Teach-back 2 phút, TESOL Mentor (tình huống lớp học → lời giảng → phản hồi 4 tiêu chí → lời giảng mẫu).
7. **Hồ sơ:** học lực (CEFR, chứng chỉ, chẩn đoán 4 kỹ năng, chỉ số), tiến độ (biểu đồ band, lịch sử đo), sổ lỗi (tự ghi khi làm sai), sổ tay giáo sinh, tài khoản (đăng nhập, đồng bộ, sao lưu tự động).
8. **Quản trị:** danh sách người dùng thật, thống kê, tìm kiếm, xuất CSV.
9. **Chung:** sáng/tối, XP & chuỗi ngày, thông báo nổi, pháo giấy.

## Ghi nhận chức năng chưa hoàn thiện (giữ nguyên trạng thái)
- AI chấm bài cần khóa `GEMINI_API_KEY` trong Supabase Secrets.
- Nội dung đề và chương đang được bổ sung dần (mục tiêu 30 đề mỗi loại, 97 chương).
