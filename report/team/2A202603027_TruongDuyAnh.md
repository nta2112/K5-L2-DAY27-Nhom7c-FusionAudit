# Báo cáo cá nhân — Trương Duy Anh - 2A202603027

## 1. Thông tin thành viên

- Họ tên: Trương Duy Anh
- MSSV: 2A202603027
- Email: 26ai.anhtd@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P2 — Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ đúng tên tệp; chạy holdout `sequence_05` sau `lock-d27`; host `sequence_03` trên CVAT)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã kiểm chứng và con số làm căn cứ:
  - Chạy `scripts/fusion_checks_l2.py` bằng `ket-qua/thresholds.yaml` trên cả 4 sequence `sequence_01..04`, thu được **8 cờ** (`sequence_01`: 2, `sequence_02`: 0, `sequence_03`: 4, `sequence_04`: 2).
  - Kiểm chứng `sequence_02` sạch (`0` cờ) không phải do ngưỡng quá lỏng: cả 3 camera đều có trung vị xe đỗ `1.60–2.07 px`, xe chạy `2.31–3.06 px` (`moving - static <= 1.46 px`), 10/10 track có `size_cv = 0.0`, `max_yaw_jump_deg = 0.0°`, `l_mean ∈ [4.21, 4.63] m`, tốc độ tối đa `13.06 m/s`, đáy box `z_bottom ∈ [-1.88, -1.73] m` và mọi frame đều có `>= 25` điểm LiDAR.
  - Đối chiếu phân bố độ lệch theo camera trên cả 4 sequence để xác nhận các ngưỡng `calib_deg = 0.5°`, `moving_px = 6.0 px`, `v_max_car_ms = 40 m/s`, `no_support_frames = 3` tách sạch các lỗi khỏi nhiễu nền.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): *[Đã đóng gói `../d27-cvat/seq03.zip` (20 frame × 3 camera) để host `sequence_03`; sẽ điền chi tiết cờ đã xác nhận ngay sau phiên mở CVAT cùng nhóm và P3 ghi `ket-qua/audit_log.csv` — ưu tiên kiểm `sequence_03 cam05` frame `0–9` và cặp `track 4 / track 6` frame `11–12`]*
- Một lần đổi ý khi thấy số liệu mới: Ban đầu chỉ nhìn dòng cờ `moving_only` của `sequence_03 cam05` (`frame 0–9`, `moving - static = 9.7 px`), mình nghĩ lỗi đồng bộ chỉ xảy ra đến frame `9`. Nhưng khi tách độ lệch theo từng track trên từng frame `10–15`, xe đỗ vẫn khớp (`2.1 px`) trong khi `track 8` (chạy tiến gần camera) vẫn lệch tăng từ `47.9 px` lên `118.5 px` — trung vị chung chỉ tụt dưới `6 px` vì `track 7` và `track 9` đi xa dần. Nhờ đó mình đổi ý, không kết luận vội phạm vi chỉ dừng ở frame `9` mà đề xuất kiểm thêm khung `10–15` trên CVAT trước khi chốt `qc6.csv`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch trung vị giữa **xe đỗ** và **xe chạy** trên cùng camera qua các frame. Trong dữ liệu nhóm vừa chạy, `sequence_01 cam03` (frame `8–19`) có cả xe đỗ (`18.7 px`) lẫn xe chạy (`20.5 px`) cùng nhảy từ nền `1.4–2.9 px` → **calibration (`calib_step`)**; ngược lại, `sequence_03 cam05` (frame `0–9`) giữ xe đỗ khớp (`1.9 px`) nhưng xe chạy lệch `12.5 px` (đỉnh `moving - static = 13.8 px`) → **đồng bộ thời gian (`moving_only`)**.

## 3. Bằng chứng

- Các tệp đã tạo / chạy lệnh / phụ trách trong `ket-qua/` và repo:
  - `TEAM.md`: điền đầy đủ thông tin P2 (`2A202603027`, `26ai.anhtd@vinuni.edu.vn`).
  - `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`: kết quả chạy `scripts/fusion_checks_l2.py` trên `sequence_01..04` bằng `ket-qua/thresholds.yaml`, và đã điền `checked=yes, correct=yes` cho 2 cờ `sequence_01` theo 2 lượt P3 đã xác minh trong `ket-qua/audit_log.csv`.
  - `ket-qua/check_report.md`: tổng hợp 8 cờ theo luật/sequence (đã cập nhật precision `1/1` cho `calib_step` và `size_drift` ở `sequence_01`), đánh giá `sequence_02` sạch (kèm đối chiếu lượt CVAT của P1), bằng chứng tách calibration vs đồng bộ và bảng độ lệch trung vị xe đỗ/xe chạy cho 12 cặp `sequence × camera`.
  - `../d27-cvat/seq03.zip`: gói task CVAT 3D (`20 frames × 3 cameras`) cho `sequence_03` đặt ngoài repo theo đúng quy định.
  - Dự kiến T4: chạy đúng 1 lần trên `data/sequence_05` sau khi có tag `lock-d27` để xuất `ket-qua/flags_holdout.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR (`moving_only`), mã nguyên nhân gốc là **`SNS`** (cảm biến/đồng hồ đồng bộ) hoặc **`PRC`** (quy trình ghép timestamp dữ liệu). Vì xe đỗ không đổi vị trí theo thời gian nên độ trễ timestamp không tạo sai lệch hình chiếu, còn xe đang chạy dịch chuyển một đoạn `v · Δt` khiến khung cuboid chiếu lên ảnh trượt khỏi thân xe.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để `sequence_05` thực sự đóng vai trò tập kiểm tra độc lập (hold-out), tránh hiện tượng nhìn lỗi trên `sequence_05` rồi tinh chỉnh ngưỡng ngược lại (data leakage / overfit ngưỡng). Khóa `ket-qua/thresholds.yaml` tại tag `lock-d27` giúp đánh giá trung thực khả năng phát hiện lỗi và tỷ lệ báo giả của bộ ngưỡng trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là: (1) **Đổi / nhầm `track_id` (`ID swap`)** giữa hai xe đứng ở hai vị trí khác nhau ở hai frame liên tiếp (như cặp track `4` và `6` ở `sequence_03` frame `11–12` nhảy `8.45 m` trong `0.1 s` → `84.5 m/s`), hoặc (2) **Lỗi đặt sai vị trí cuboid** khiến cùng một chiếc xe bị nhảy tọa độ đột ngột sang vị trí khác. Chỉ cần dùng **1 lượt mở ảnh** tại đúng frame xảy ra bước nhảy (frame `t` hoặc so sánh ngay frame `t-1 → t` của cùng track trên camera thấy rõ cả hai vùng) để xem track ID đó đang gán sang một chiếc xe hoàn toàn khác (`ID swap`) hay bị kéo lệch khỏi xe ban đầu sang khoảng trống.
