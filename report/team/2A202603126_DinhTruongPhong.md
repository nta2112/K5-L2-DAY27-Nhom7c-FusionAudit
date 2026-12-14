# Báo cáo cá nhân — Đinh Trường Phong - 2A202603126

## 1. Thông tin thành viên

- Họ tên: Đinh Trường Phong
- MSSV: 2A202603126
- Email: 26ai.phongdt@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P1 — Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố; host `sequence_02` trên CVAT)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ:
  - `moving_speed_ms: 2.0`: trên 41 track ở `track_health_01..04.csv`, 24 xe đỗ đều `<= 0.75 m/s` và 17 xe chạy đều `>= 6.77 m/s`, chọn `2.0 m/s` nằm giữa khoảng trống.
  - `moving_px: 6.0`: ở `seq01/02/04` và các cam sạch, `moving - static` tối đa `3.8–4.5 px`; riêng `seq03 cam05` trung vị `9.7 px` (đỉnh `13.8 px`).
  - `size_cv: 0.05`: `38/41` track có `size_cv = 0.0`, `2/41` track khoảng `0.021`, tách rõ `seq01 track 3` đạt `0.1111`.
  - `yaw_jump_deg: 120`: `40/41` track là `0.0°`, tách rõ `seq03 track 2` bị lật `180.0°` và tránh báo giả khi xe rẽ.
  - `v_max_car_ms: 40`: tốc độ bước bình thường tối đa `14.1 m/s`, tách rõ `ID swap` `84.5 m/s` ở `seq03 track 4 & 6`.
  - `calib_min_frames: 3` & `no_support_frames: 3`: lọc nhiễu 1–2 frame (0.1–0.2 s), vẫn bắt `calib_step` (12 frame), `moving_only` (10 frame) và `seq04 track 90` mất điểm 8 frame.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_02`, frame `0`, `track_id=1` (xe đỗ `0.53 m/s`), `cam01` (`u≈1862`) và `cam05` (`u≈1174`) — **không có lỗi** (cuboid khớp điểm LiDAR và ảnh trên cả hai camera; `cam03` có `u≈4048` ngoài khung hình). Xác nhận `sequence_02` sạch (0 cờ) và bộ ngưỡng không bị đặt quá lỏng (ghi tại `ket-qua/audit_log.csv` dòng 4).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu định giữ nguyên ngưỡng mặc định `moving_speed_ms: 1.0` và `v_max_car_ms: 50`, nhưng sau khi xem phân bố 41 track trên `track_health_01..04.csv` (xe đỗ `<= 0.75 m/s` vs xe chạy `>= 6.77 m/s`; bước vận tốc bình thường tối đa `14.1 m/s` vs ID swap `84.5 m/s`), đã điều chỉnh thành `moving_speed_ms: 2.0` và `v_max_car_ms: 40` để đặt ngưỡng đúng giữa khoảng trống phân bố; đồng thời khi thấy `sequence_02` có 0 cờ đã nghi ngưỡng lỏng nhưng sau khi kiểm trực tiếp trên CVAT (`track 1`) và đối chiếu residual `<= 4.5 px` đã xác nhận `sequence_02` sạch và giữ nguyên ngưỡng.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu giữa **xe đỗ** và **xe chạy** trên cùng camera: lệch calibration làm cả xe đỗ lẫn xe chạy lệch như nhau (theo bước nhảy từ một frame), còn lệch đồng bộ thời gian giữ xe đỗ khớp ảnh và chỉ làm xe chạy lệch tăng theo vận tốc.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - `TEAM.md`: điền thông tin P1 (`2A202603126`, `26ai.phongdt@vinuni.edu.vn`).
  - `ket-qua/track_health_01..04.csv`: phân tích phân bố 41 track trên `sequence_01..04`.
  - `ket-qua/thresholds.yaml`: chốt toàn bộ ngưỡng kèm `# lý do:` từ số liệu thực tế.
  - `ket-qua/audit_log.csv` (dòng 4): lượt kiểm tra `P1` trên `sequence_02`, frame `0`, `track_id=1`, `cam01+cam05` (host task `D27-NHOM7C-seq02` trên CVAT v2.85.0).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi **đồng bộ thời gian** (`moving_only`), mã nguyên nhân **`SNS`** (hoặc **`PRC`**). Xe đỗ đứng yên nên dù lệch timestamp vị trí 3D và ảnh vẫn khớp; xe chạy di chuyển thêm một đoạn trong khoảng trễ thời gian nên cuboid chiếu lên ảnh bị trượt khỏi thân xe.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để tránh rò rỉ dữ liệu kiểm tra (data leakage / điều chỉnh ngưỡng theo tập kiểm thử). Khóa `thresholds.yaml` bằng tag `lock-d27` giúp `sequence_05` đóng vai trò hold-out độc lập, đánh giá khách quan khả năng tổng quát hóa của bộ ngưỡng.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể: (1) **Nhầm / đổi track ID (`ID swap`)** giữa hai xe ở hai vị trí khác nhau trong hai frame liên tiếp, hoặc (2) **Lỗi gán nhãn / nhảy tọa độ cuboid** bất thường của cùng một xe. Mở 1 lượt ảnh tại frame chuyển tiếp của track đó trên camera nhìn rõ nhất để xem track ID đang gắn với hai chiếc xe khác nhau (ID swap) hay vẫn là một xe nhưng box bị kéo/nhảy vị trí.
