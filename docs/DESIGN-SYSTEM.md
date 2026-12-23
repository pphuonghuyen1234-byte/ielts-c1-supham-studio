# C1 STUDIO — Design System 3.0 (Minimal)

## Màu
| Token | Sáng | Dùng cho |
|---|---|---|
| `--navy` | #102B50 | Nút chính, mục menu đang chọn, tiêu đề |
| `--primary` | #159C9A | Màu nhấn: tiến độ, trạng thái, liên kết, ô đang chọn |
| `--bg` | #F7F9FC | Nền trang |
| `--card` | #FFFFFF | Bề mặt thẻ |
| `--border` | #E8EDF3 | Viền mảnh |
| `--ink` | #172B4D | Chữ chính |
| `--muted` | #718096 | Chữ phụ |
| `--amber` / `--rose-ink` | #A3620A / #B42318 | Cảnh báo / lỗi |

Chế độ tối dùng cùng tên token (thuộc tính `data-theme="mist"`).

## Chữ
Inter / Be Vietnam Pro. 4 cỡ chính: tiêu đề trang 22px, tiêu đề thẻ 17px, nội dung 15px, chú thích 12–13px.

## Thành phần dùng chung
- `.btn` + `.btn-primary` (navy) · `.btn-accent` (teal) · `.btn-soft` · `.btn-outline` · `.btn-ghost`; có hover, focus-visible (viền teal), active, disabled.
- `.card` (bo 16px, viền mảnh, bóng rất nhẹ), `.card-soft` (nền xám nhạt, không viền).
- `.tile` (ô vuông/ô chữ nhật bấm được), `.t-ic`, `.t-badge`.
- `.section-h` (tiêu đề khối + liên kết "Chi tiết").
- `.sub-tab` (thanh chọn chế độ), `.seg` (công tắc nhỏ), `.chip-select` (ô thả xuống).
- `.ic` + `ic('tên')`: icon Lucide nội tuyến (sprite `<symbol>` trong index.html, tạo bằng `tools/build_icons.py`). Không dùng emoji ở giao diện chính.
- `.empty-state`, `.stat-row`, `.ic-box`.

## Bố cục responsive
- Máy tính ≥1200px: menu trái cố định 248px, nội dung tối đa 1240px.
- Máy tính bảng 768–1199px: menu trái thu gọn 76px (chỉ icon), nút mở rộng ở đầu menu.
- Điện thoại <768px: thanh menu dưới cố định, nội dung xếp dọc, nút cao ≥42px.

## Đầu trang
Logo (điện thoại) · tiêu đề trang · tìm kiếm (Ctrl/⌘ K: mục, học phần, chương, dạng bài, đề thi; gõ không dấu được) · thông báo (lấy từ dữ liệu thật: chưa đo trình độ, phút học còn thiếu, thẻ chưa thuộc, lỗi chưa chữa, đề mới) · sáng/tối · tài khoản.
