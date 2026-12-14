# Báo cáo cá nhân — NguyenTruongAn - 2A202603110

## 1. Thông tin thành viên

- Họ tên: Nguyễn Trường An
- MSSV: 2A202603110
- Email: 26ai.annt5@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P3 — Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối: giữ giờ, 5 slide, `group_report`; host `sequence_01`).

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất giữ quỹ mở ảnh dưới 30 lượt (hiện dùng `8 / 30` lượt), kiểm tra `calib_step` dựa trên bước nhảy ma trận `cam_to_velo` (`1.10°` ở `cam03` sequence 01) và `size_drift` (`+25%` chiều dài `l`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_01`, frame `8`, `cam03` (`calib_step 1.10°`) — **Đúng**, vì ma trận `cam_to_velo` của `cam03` nhảy `1.10°` tại frame 8 và giữ nguyên đến frame 19. Ngoài ra `track 3` (frame 10–19) bị tăng chiều dài `l` từ `4.35m` lên `5.44m` (`+25%`) trong khi xe đứng yên.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu nghi `track 3` ở `sequence_01` có thể do xe đổi góc nhìn/che khuất, nhưng khi kiểm tra `labels.json` thấy tọa độ `(x, y, z)` gần như đứng yên và `l` nhảy đúng `+25%` từ frame 10 nên xác nhận lỗi gán nhãn (`LBL`).
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Xe đỗ và xe chạy lệch giống nhau là lỗi **calibration** (nhảy bước đột ngột trên 1 camera); xe đỗ khớp nhưng xe chạy lệch theo hướng chuyển động là lỗi **đồng bộ thời gian** (sync).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`:
  - `ket-qua/audit_log.csv`: ghi nhận và quản lý quỹ `8 / 30` lượt cho toàn nhóm (trực tiếp kiểm tra 2 dòng `sequence_01`).
  - `ket-qua/flags_01.csv`: xác nhận `checked=yes, correct=yes` cho 2 cờ trên `sequence_01`.
  - `TEAM.md`: ghi nhận T1 (ba nhân chứng frame 0, `sequence_01`).
  - `report/team/group_report.md`: tổng hợp báo cáo nhóm.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi **đồng bộ thời gian** giữa camera và LiDAR (`moving_only` sync offset). Mã nguyên nhân: `PRC` (quy trình/xử lý dữ liệu; cũng chấp nhận `SNS`).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để tránh **data leakage / overfitting** vào tập holdout (`sequence_05`), đảm bảo đánh giá khách quan khả năng tổng quát hóa của bộ luật kiểm tra trước khi bàn giao.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là **(1) ID switch** (hai xe đổi ID cho nhau giữa 2 frame liên tiếp) hoặc **(2) lỗi vị trí/box nhảy** (box bị gán sai vị trí ở 1 frame). Mở ảnh tại 2 frame liên tiếp (ví dụ frame `t` và `t+1`) để xem có đúng 2 xe khác nhau bị tráo ID hay chỉ 1 xe bị kéo lệch box.
