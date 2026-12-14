# Quyết định bàn giao · Day 27

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| sequence_01 | cam03 (frame 8–19), track 3 (frame 10–19) | Rework | `cam03` nhảy calib `1.10°` tại frame 8; `track 3` tăng chiều dài `+25%` (`4.35m` -> `5.44m`) | `SNS` + `LBL`: hiệu chỉnh lại calib `cam03` và sửa lại box `track 3` |
| sequence_02 | Toàn sequence | Release | `0` cờ vi phạm | Đạt chuẩn bàn giao |
| sequence_03 | cam05 (frame 0–9), track 2 (6–9), track 4 & 6 (11–12) | Rework | `cam05` lệch moving-static `9.7 px`; `track 2` lật `180°`; `track 4 & 6` nhảy `84 m/s` (ID switch) | `PRC` + `LBL`: đồng bộ lại `cam05`, sửa `yaw_flip` và tách lại ID |
| sequence_04 | track 5 (frame 0–19), track 90 (frame 4–11) | Rework | `track 5` Car dài `l=9.50m`; `track 90` có `<10` điểm LiDAR trong `8` frame | `LBL` + `MDL`: sửa kích thước `track 5`, kiểm tra/xóa box ma `track 90` |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
