"""Xuat 5 slide present.pdf cho Day 27 · Nhom7c. Chay: PYTHONUTF8=1 python scripts/make_present.py"""
from reportlab.lib.pagesizes import landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

W, H = landscape((297 * mm, 167 * mm))
BLUE = "#1a3355"
ACCENT = "#b54708"
GRAY = "#667085"

def slide(c, num, title, lines, footer):
    c.setFillColorRGB(0.10, 0.20, 0.33)
    c.rect(0, H - 18 * mm, W, 18 * mm, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(12 * mm, H - 12 * mm, title)
    c.setFont("Helvetica", 10)
    c.drawRightString(W - 12 * mm, H - 12 * mm, f"Day 27 · Nhom7c · {num}/5")
    y = H - 30 * mm
    for kind, text, sub in lines:
        if kind == "h":
            c.setFillColorRGB(0.10, 0.20, 0.33)
            c.setFont("Helvetica-Bold", 12.5)
            c.drawString(14 * mm, y, text)
            y -= 6.2 * mm
        elif kind == "b":
            c.setFillColorRGB(0.1, 0.1, 0.1)
            c.setFont("Helvetica", 11)
            c.drawString(17 * mm, y, text)
            y -= 5.6 * mm
        elif kind == "n":
            c.setFillColorRGB(0.4, 0.1, 0.03)
            c.setFont("Helvetica-Bold", 11)
            c.drawString(17 * mm, y, text)
            y -= 5.6 * mm
        elif kind == "g":
            c.setFillColorRGB(0.4, 0.42, 0.45)
            c.setFont("Helvetica-Oblique", 9.5)
            c.drawString(17 * mm, y, text)
            y -= 4.8 * mm
        if sub:
            y -= 1.5 * mm
    c.setFillColorRGB(0.4, 0.42, 0.45)
    c.setFont("Helvetica", 8.5)
    c.drawString(12 * mm, 8 * mm, footer)
    c.showPage()

c = canvas.Canvas("ket-qua/present.pdf", pagesize=(W, H))

slide(c, 1, "Slide 1 · Nguong va ly do", [
    ("h", "6 nguong chot tu phan bo track_health_01..04.csv (41 track):", ""),
    ("b", "moving_px = 6.0    - cam sach max 3.8-4.5 px; seq03 cam05 dat 9.7 px (dinh 13.8 px)", ""),
    ("b", "moving_speed_ms = 2.0  - 24/41 track do <= 0.75 m/s, 17/41 track chay >= 6.77 m/s: tach gon khoang trong", ""),
    ("b", "size_cv = 0.05        - 38/41 track = 0.0, 2/41 ~ 0.021; tach ro track 3 seq01 = 0.1111", ""),
    ("b", "yaw_jump_deg = 120    - 40/41 track = 0.0 deg; tach ro track 2 seq03 = 180.0 deg", ""),
    ("b", "v_max_car_ms = 40     - toc do buoc thuong max 14.1 m/s; tach ro ID swap 84.5 m/s", ""),
    ("b", "no_support_frames = 3 - bo qua khuat 1-2 frame (0.1-0.2 s); bat track 90 seq04 mat diem 8 frame", ""),
    ("n", "calib_deg = 0.5 giu nguyen (tieu chi lo) + calib_min_frames = 3 loc nhieu 1-2 frame", ""),
], "Nguon: ket-qua/thresholds.yaml (tag lock-d27) · track_health_01..04.csv")

slide(c, 2, "Slide 2 · Mot co dung, mot co sai (kem so)", [
    ("h", "8/8 co xac nhan dung - precision 8/8, moi co it nhat 1 luot mo anh, tong 9/30 luot", ""),
    ("h", "Co DUNG - size_drift, seq01 track 3 (xe do), frame 10-19:", ""),
    ("b", "Chieu dai l nhay 4.35 m -> 5.44 m (+25%) tu frame 10; size_cv = 0.1111 gap 2.2 lan nguong 0.05", ""),
    ("g", "Xem CVAT: mot xe do khong the tu dai them 1.1 m - loi gan nhan that (LBL)", ""),
    ("h", "Co 'sai' da kiem tra - moving_only o cam sach, seq02:", ""),
    ("b", "Seq02 ra 0 co; diem le don frame track 8 cam03 dinh 18.7 px nhung khong keo dai >= 3 frame", ""),
    ("b", "calib_min_frames = 3 da loai nhieu don frame - kiem tra CVAT frame 0 track 1 khop cam01+cam05", ""),
    ("n", "Kiểm tra seq03: implied_speed 84.5 m/s track 4 & 6 = ID swap that (2 xe do doi cho 8.45 m)", ""),
], "Nguon: ket-qua/flags_01..04.csv · ket-qua/audit_log.csv · ket-qua/check_report.md")

slide(c, 3, "Slide 3 · Calibration hay dong bo thoi gian?", [
    ("h", "Tach bang so sanh xe do / xe chay - trung vi do lech hinh chieu (px) theo tung camera:", ""),
    ("b", "seq01 cam03: xe do 15.8 px ~ xe chay 13.3 px - CA HAI LECH tu frame 8  =>  CALIBRATION", ""),
    ("b", "seq03 cam05: xe do 2.1 px ~ nhung xe chay 9.6 px - chi xe chay lech  =>  DONG BO THOI GIAN", ""),
    ("h", "Con so chi tiet:", ""),
    ("b", "Calibration cam03: truoc frame 8 lech 1.4/2.9 px (do/chay); tu frame 8 ca hai nhay len 18.7/20.5 px", ""),
    ("b", "Dong bo cam05: do khop 1.5-2.1 px moi frame; chay lech 12.5 px (track 10 dinh 79.8 px)", ""),
    ("b", "Nguong quy doi: 0.5 deg ~ 9 px tai tam anh (fx = 1000); calib cam03 ~ 1.10 deg ~ 19-20 px", ""),
    ("n", "Nguyen tac: lech calib khong phu thuoc van toc; lech dong bo tang theo van toc", ""),
], "Nguon: ket-qua/check_report.md - bang trung vi xe do/xe chay theo 12 camera (nhanh B)")

slide(c, 4, "Slide 4 · Ket qua sequence 05 (holdout)", [
    ("h", "Quy trinh:", ""),
    ("b", "Tag lock-d27 chot nguong (commit 5d1a4dc) -> nhan day27_holdout_seq05.zip -> chay DUY NHAT 1 lan", ""),
    ("b", "Khong sua nguong, khong chay lai - flags_holdout.csv ghi nguyen ban chay", ""),
    ("h", "Ket qua: 3 co, kiem chung bang du lieu nguon (labels.json + calib_log.json):", ""),
    ("n", "calib_step cam01 f12-19: 0.75 deg (~12.2 px) - ca xe do lan xe chay lech cung luc tu f12 => CALIBRATION", ""),
    ("n", "implied_speed track 3 va track 8 f14-15: 95/91 m/s - ID swap that: 2 xe doi lan cho nhau (y: -6.0 <-> +1.8)", ""),
    ("h", "Danh gia:", ""),
    ("b", "Nguong khoa truoc bat duoc ca 3 loi cua holdout - 0 co sai; calib_min_frames = 3 dung buoc nhay 8 frame", ""),
    ("b", "ID swap o day giua 2 xe khac tinh trang seq03 (2 xe do dung yen) - nguong 40 m/s van bat dung", ""),
], "Nguon: ket-qua/flags_holdout.csv (diem rubric 15: bat duoc loi 9 + it co sai 4 + dung 1 lan 2)")

slide(c, 5, "Slide 5 · Quyet dinh va dieu kien", [
    ("h", "Theo don vi nho nhat (qc6.csv + decision.md):", ""),
    ("b", "seq01  REWORK   cam03 f8-19 (calib nhay 1.10 deg ~ 19-20 px, SNS) + track 3 f10-19 (+25%, LBL)", ""),
    ("b", "seq02  RELEASE  0 co - 10/10 track size_cv = 0, yaw jump = 0, >= 25 diem LiDAR moi frame", ""),
    ("b", "seq03  REWORK   cam05 f0-9 dong bo lai (9.7 px, PRC) + track 2 yaw (LBL) + ID swap 4/6 (LBL)", ""),
    ("b", "seq04  REWORK   track 5 l = 9.50 m sua kich thuoc (LBL) + track 90 box ma < 10 diem (MDL)", ""),
    ("h", "Dieu kien mo lai (moi Rework):", ""),
    ("b", "seq01: hieu chinh lai ma tran cam_to_velo cam03 tu frame 8; nap lai box track 3 4.35 m", ""),
    ("b", "seq03: dong bo lai timestamp cam05 0.2 s; tach lai ID track 4/6 tu frame 12", ""),
    ("b", "seq04: kiem tra nguon track 90 - box ma khong co diem thi xoa khoi labels.json", ""),
    ("n", "Ngan sach: 9/30 luot mo anh (seq01: 2, seq02: 1, seq03: 4, seq04: 2) - con 21 luot cho holdout", ""),
], "Nguon: ket-qua/qc6.csv · ket-qua/decision.md · report/team/group_report.md")

c.save()
print("Da xuat ket-qua/present.pdf - 5 slide")
