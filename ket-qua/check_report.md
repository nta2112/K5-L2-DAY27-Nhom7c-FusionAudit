# Bảng đúng/sai của bộ kiểm tra · Day 27

*(Đã chạy `scripts/fusion_checks_l2.py` trên `sequence_01..04` bằng `ket-qua/thresholds.yaml`; đã xác nhận `checked/correct` cho cả 8 cờ theo 9 lượt trong `ket-qua/audit_log.csv` — seq01 (P3), seq02 làm quen (P1), seq03 (P2), seq04 (P4).)*

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | `sequence_01` | 1 | 1 | 1 | 0 | `1/1` | `cam03`, frame `8–19`, trung vị `1.10 deg` (`~19–20 px`); P3 xác minh khớp `calib_log.json` |
| `moving_only` | `sequence_03` | 1 | 1 | 1 | 0 | `1/1` | `cam05`, frame `0–9`, `moving - static = 9.7 px`; P2 xác minh CVAT (mốc quan sát track `8` — xe chạy gần camera) |
| `size_plausible` | `sequence_04` | 1 | 1 | 1 | 0 | `1/1` | track `5`, frame `0–19`, `l=9.50 w=1.77 h=1.50` (`> 6.0 m`); P4 xác minh CVAT: dài bất thường suốt frame `0–19` |
| `size_drift` | `sequence_01` | 1 | 1 | 1 | 0 | `1/1` | track `3`, frame `10–19`, `25% vs first frames` (`l`: `4.35 m -> 5.44 m`, `size_cv=0.1111`); P3 xác minh |
| `yaw_flip` *(trong `size_drift`)* | `sequence_03` | 1 | 1 | 1 | 0 | `1/1` | track `2`, frame `6–9`, góc yaw lật `-180° -> 0° -> -180°` (quay lại `-180°` từ frame `10`); P2 xác minh CVAT |
| `implied_speed` | `sequence_03` | 2 | 2 | 2 | 0 | `2/2` | track `4` & track `6`, frame `11–12`, `84 m/s` — **ID swap xác nhận**: hai xe đỗ đổi chỗ nhau (track `4`: x `23.03 → 31.48`; track `6`: x `31.54 → 23.09`, cách nhau `8.45 m`); P2 xác minh CVAT |
| `no_support` | `sequence_04` | 1 | 1 | 1 | 0 | `1/1` | track `90`, frame `4–11`, `< 10 pts` (thực tế `0` điểm LiDAR trên mặt đường trong cả 8 frame); P4 xác minh CVAT: đứng yên tại `(22.0, -9.0)` |
| **Tổng** | `sequence_01..04` | **8** | **8** | **8** | **0** | `8/8` | `sequence_02` sạch (`0` cờ; P1 đã kiểm tra CVAT track `1` frame `0` khớp `cam01+cam05`) |

## Sequence sạch và đánh giá độ chặt của ngưỡng

- **`sequence_02` không phát sinh cờ nào (`0` cờ).**
- Kiểm tra phân bố `sequence_02` cho thấy **ngưỡng không bị quá lỏng**:
  - Độ lệch hình chiếu theo camera: cả 3 camera đều có trung vị xe đỗ `1.6–2.1 px`, trung vị xe chạy `2.3–3.1 px`, hiệu `moving - static` chỉ `0.4–1.5 px` (thấp hơn rất nhiều so với ngưỡng `calib_deg = 0.5° ≈ 9 px` và `moving_px = 6.0 px`). Chỉ có vài điểm lẻ đơn frame ở track `8` (`cam03` frame `8–10`, đỉnh `18.7 px` ở 1 frame) nhưng không kéo dài ở cấp camera.
  - Hình học cuboid và hỗ trợ LiDAR: cả 10/10 track đều có `size_cv = 0.0`, `max_yaw_jump_deg = 0.0°`, chiều dài `l_mean = 4.21–4.63 m` (trong `[3.0, 6.0] m`), tốc độ tối đa `13.06 m/s` (`<< 40 m/s`), đáy box `z_bottom ∈ [-1.88, -1.73] m` và mọi frame đều có `>= 25` điểm LiDAR.
  - Kiểm chứng trực tiếp trên CVAT (lượt làm quen T1 của P1 trong `audit_log.csv`): `sequence_02` frame `0` track `1` (xe đỗ `0.53 m/s`) cuboid khớp điểm LiDAR và ảnh trên cả `cam01` (`u~1862`) và `cam05` (`u~1174`).
- Kết luận: giữ nguyên `ket-qua/thresholds.yaml`, không cần siết ngưỡng vì `sequence_02` thực sự sạch.

## Phân biệt đồng bộ và calibration

- **Calibration (`calib_step`) — `sequence_01`, `cam03`, frame `8–19`:**
  - Trước bước nhảy (frame `0–7`): xe đỗ lệch trung vị `1.4 px` (vd. track `4`: `1.1 px`, track `2`: `1.5 px`), xe chạy lệch trung vị `2.9 px` (vd. track `7`: `2.8 px`, track `9`: `3.2 px`).
  - Từ frame `8–19`: **cả xe đỗ lẫn xe chạy đồng loạt nhảy lên ~19–20 px**: xe đỗ lệch trung vị `18.7 px` (track `2`: `16.2 px`, track `4`: `18.9 px`, track `5`: `29.9 px`, track `6`: `17.7 px`), xe chạy lệch trung vị `20.5 px` (track `7`: `21.7 px`, track `9`: `20.6 px`, track `10`: `16.7 px`). Đây là dấu hiệu lệch **calibration (`SNS`)** dạng bước nhảy từ frame `8`.
- **Đồng bộ thời gian (`moving_only`) — `sequence_03`, `cam05`, frame `0–9`:**
  - Xe đỗ vẫn khớp ảnh: trung vị `1.9 px` (track `3`: `1.7 px`, track `4`: `2.1 px`, track `5`: `1.5 px`, track `6`: `1.8 px`).
  - Xe chạy lệch rõ rệt: trung vị `12.5 px` (track `7`: `10.9 px`, track `8`: `20.1 px`, track `9`: `7.5 px`, track `10`: `79.8 px`), tạo khoảng cách `moving - static = 9.7 px` (đỉnh `13.8 px` tại frame `3`). Lưu ý thêm: sang frame `10–15`, xe đỗ vẫn `2.1 px` nhưng track `8` chạy gần camera tiếp tục lệch `47.9–118.5 px` trong khi track `7/9` chạy xa dần nên trung vị chung giảm xuống dưới `6 px` — cần kiểm thêm frame `10–15` trên CVAT khi xét phạm vi lỗi `cam05`. Đây là dấu hiệu lệch **đồng bộ thời gian (`SNS` hoặc `PRC`)**.

## Bảng độ lệch trung vị xe đỗ / xe chạy theo từng camera (`sequence_01..04`)

| Sequence | Camera | Trung vị xe đỗ (px) | Trung vị xe chạy (px) | Hiệu `moving - static` (px) | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| `sequence_01` | `cam01` | 2.41 | 2.01 | -0.40 | Khớp |
| `sequence_01` | `cam03` | **15.84** *(f0–7: 1.4; f8–19: 18.7)* | **13.28** *(f0–7: 2.9; f8–19: 20.5)* | -2.57 | Lệch cả hai nhóm từ frame 8 → **Calibration** |
| `sequence_01` | `cam05` | 2.44 | 2.15 | -0.29 | Khớp |
| `sequence_02` | `cam01` | 1.70 | 2.31 | 0.61 | Khớp (sequence sạch) |
| `sequence_02` | `cam03` | 1.60 | 3.06 | 1.46 | Khớp (sequence sạch) |
| `sequence_02` | `cam05` | 2.07 | 2.50 | 0.43 | Khớp (sequence sạch) |
| `sequence_03` | `cam01` | 2.19 | 1.71 | -0.48 | Khớp |
| `sequence_03` | `cam03` | 2.05 | 2.23 | 0.17 | Khớp |
| `sequence_03` | `cam05` | 2.08 *(f0–9: 1.9)* | **9.59** *(f0–9: 12.5)* | **+7.51** *(f0–9: +10.6)* | Xe đỗ khớp, xe chạy lệch → **Đồng bộ thời gian** |
| `sequence_04` | `cam01` | 2.58 | 2.09 | -0.50 | Khớp |
| `sequence_04` | `cam03` | 1.79 | 2.92 | 1.12 | Khớp |
| `sequence_04` | `cam05` | 3.08 | 2.31 | -0.78 | Khớp |

*(Đơn vị tham chiếu: `0.5° ≈ 9 px` tại tâm ảnh với `fx = 1000 px` trên cả 3 camera.)*
