# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Nhom7c (K5-L2)
- Nhánh thực hiện: B (2 luật mới + bảng trung vị xe đỗ/xe chạy)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `8 / 30` lượt (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

Chưa chạy holdout `sequence 05` (chờ khóa tag `lock-d27` và xuất `ket-qua/flags_holdout.csv`).

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- `sequence_01`: **Rework** (`cam03` calib nhảy `1.10°` tại frame 8; `track 3` tăng chiều dài `+25%` từ frame 10–19).
- `sequence_02`: **Release** (`0` cờ vi phạm).
- `sequence_03`: **Rework** (`cam05` lệch moving-static `9.7 px`; `track 2` lật `180°`; `track 4 & 6` ID switch `84 m/s`).
- `sequence_04`: **Rework** (`track 5` Car dài `9.50m`; `track 90` `<10` điểm LiDAR trong 8 frame).

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
