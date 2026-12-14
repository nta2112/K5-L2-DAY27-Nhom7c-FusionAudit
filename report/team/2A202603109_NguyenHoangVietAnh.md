# Báo cáo cá nhân — NguyenHoangVietAnh - 2A202603109

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hoàng Việt Anh
- MSSV: 2A202603109
- Email: 26ai.anhnhv@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P4 — Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số; host `sequence_04`).

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Kiểm soát các cờ `size_plausible` (xe con `Car` có `l=9.50m` vượt ngưỡng hợp lý ~4–5m) và `no_support` (`< 10` điểm LiDAR trong nhiều frame liên tiếp).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_04`, frame `0–19`, `track 5` (`size_plausible`, `l=9.50 w=1.77 h=1.50`) — **Đúng**, vì `Car` dài `9.50m` bất thường suốt 20 frame. Ngoài ra `track 90` (frame `4–11`) có `< 10` điểm LiDAR trong 8 frame liên tiếp dù đứng yên tại `(22.0, -9.0)`.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu nghi `track 90` ở `sequence_04` chỉ bị che khuất tạm thời, nhưng khi thấy box đứng yên tại `(22.0, -9.0)` suốt 8 frame (4–11) với `< 10` điểm LiDAR thì xác nhận đây là **box ma** (`no_support`).
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch giữa **xe đỗ** và **xe chạy** — nếu cả hai lệch như nhau trên một camera là lỗi **calibration**; nếu xe đỗ khớp mà chỉ xe chạy lệch tỷ lệ theo tốc độ là lỗi **đồng bộ**.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`:
  - `ket-qua/flags_04.csv`: xác nhận `checked=yes, correct=yes` cho 2 cờ (`track 5` và `track 90`).
  - `ket-qua/audit_log.csv`: 2 dòng `reviewer=P4` trên `sequence_04`.
  - `ket-qua/qc6.csv` và `ket-qua/decision.md`: tổng hợp bảng QC và quyết định bàn giao (`Rework`/`Release`) kèm con số làm bằng chứng cho `sequence_01`–`sequence_04`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi **đồng bộ thời gian** giữa camera và LiDAR (`moving_only`). Mã nguyên nhân: `PRC` (hoặc `SNS`).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ tính khách quan cho tập kiểm tra độc lập (holdout `sequence_05`), không tinh chỉnh ngưỡng theo kết quả trên tập test.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là **(1) ID switch** giữa 2 track gần nhau hoặc **(2) lỗi gán sai tọa độ box** ở một frame. Mở ảnh ở cặp frame liên tiếp xảy ra bước nhảy để kiểm tra xem ID có bị tráo giữa hai xe hay không.
