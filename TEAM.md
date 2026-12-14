# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): Nhom7c
- Lớp / Level: K5-L2
- Nhánh thực hiện: A / B / C *(chốt trước buổi — đề xuất B: 2 luật mới + bảng trung vị xe đỗ/xe chạy)*
- Repo nhóm: `K5-L2-DAY27-Nhom7c-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Đinh Trường Phong | 2A202603126 | 26ai.phongdt@vinuni.edu.vn | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Trương Duy Anh | 2A202603027 | 26ai.anhtd@vinuni.edu.vn | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp; chạy holdout seq05; host seq03) |
|   3 | Nguyễn Trường An |2A202603110 |26ai.annt5@vinuni.edu.vn | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối: giữ giờ, 5 slide, group_report; host seq01) |
|   4 | Nguyễn Hoàng Việt Anh | 2A202603109 | 26ai.anhnhv@vinuni.edu.vn | P4 | Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số; host seq04) |

*(Mỗi thành viên tự điền MSSV + Email của mình. Phong host seq02.)*

## Quy trình làm online · kiểm soát quỹ 30 lượt mở ảnh

- **Mỗi sequence 01–04 chỉ nằm trên một máy CVAT:** An host seq01, Phong host seq02, Duy Anh host seq03, Việt Anh host seq04. Ai cần xem sequence nào thì xin người đó share màn hình — không ai tự mở được sequence không host.
- **Không mở ảnh khi chưa được duyệt:** nhắn vào group chat `P2 xin mở seq03, frame 12, cam03, track 7 — lý do: ...`. P3 (An) kiểm quỹ (tổng < 30, seq < 10, track < 3) rồi mới cho share màn hình.
- **Mọi lượt xem qua screen share**, cả nhóm cùng nhìn: một lượt, nhiều mắt. Xem lại ảnh đã mở không tốn quỹ — tra `audit_log.csv` trước khi xin mở mới.
- **P3 là người duy nhất ghi `ket-qua/audit_log.csv`** ngay trong lúc share (đủ `track_id`, `reason`, `finding`; cột `reviewer` ghi bí danh), rồi **push ngay lên GitHub**. Ghim tin nhắn `Quỹ: N/30` trong group chat, cập nhật mỗi lượt.
- **Chạy `python -m labkit --checkpoint flags` vài lần trong buổi** để phát hiện sớm vi phạm tên tệp/cột/quỹ. Mốc 20 lượt: P3 cảnh báo cả nhóm; ≥ 25 chỉ mở khi thật cần. Để dành ~5–8 lượt cho sequence 05 và dự phòng T5.
- **Trước mỗi phiên làm: `git pull`** để thấy quỹ còn lại mới nhất.

## Phân công theo chặng

| Chặng | Chủ lực | Hỗ trợ |
| --- | --- | --- |
| T1 (0–15′) Điền TEAM.md, tạo task CVAT | P3 An (ghi nhận T1) | Cả 4 cài máy, host sequence của mình |
| T2 (15–40′) Ngưỡng | P1 Phong | P2 chạy `--health` cho 4 sequence |
| T3 (40–80′) Cờ + nhật ký → tag `lock-d27` | P2 Duy Anh + P3 An | P1, P4 xác nhận cờ trên CVAT; cả nhóm review trước khi tag |
| T4 (80–95′) Holdout seq05 chạy 1 lần | P2 Duy Anh | Cả nhóm theo dõi, không sửa ngưỡng |
| T5 (95–135′) QC 6 + quyết định + báo cáo | P4 Việt Anh | P3 dồn 5 slide; mỗi người tự viết báo cáo cá nhân + Exit ticket |
| T6 (135–180′) Trình bày 6′ + chất vấn 3′ | P3 An trình bày | P1/P2/P4 trả lời chất vấn phần của mình |

Việc chung: mỗi người xem ≥ 3 cờ mỗi luật trên CVAT (báo `finding` cho P3 ghi log) và tự viết `report/team/<MSSV>_<HoTen>.md` gồm 3 câu Exit ticket. Trước buổi: P1 fork repo (đã xong — `nta2112/K5-L2-DAY27-Nhom7c-FusionAudit`), mời collaborator; cả 4 cài môi trường + CVAT ≥ 2.84.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: track 1 (speed 0.58 m/s), track 3 (speed 0.58 m/s)
- Xe chạy track: track 7 (speed 13.05 m/s), track 10 (speed 13.36 m/s)
- Nhân chứng đang bất đồng (nếu có): Frame 0 chưa bất đồng; từ frame 8 `cam03` lệch calib 1.10°, từ frame 10 `track 3` lệch kích thước +25%

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
