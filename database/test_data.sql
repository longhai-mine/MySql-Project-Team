-- =========================================
-- 2. DU LIEU SINH_VIEN
-- =========================================

INSERT INTO SINH_VIEN
(MSSV, HovaTen, Ngaysinh, Gioitinh, Khoa)
VALUES
('26120075', 'HO VIET DUNG', '2008-03-15', 'Nam', 'CNTT'),
('26120085', 'TO NHAT DUY', '2008-07-22', 'Nam', 'CNTT'),
('26120088', 'TRUONG KHANH DUY', '2007-11-09', 'Nam', 'CNTT'),
('26120092', 'NGUYEN HOANG LONG HAI', '2008-05-18', 'Nam', 'CNTT'),
('26120102', 'DANG HOANG HIEP', '2008-01-26', 'Nam', 'CNTT'),
('26120115', 'HO HUY HOANG', '2008-09-12', 'Nam', 'CNTT'),
('26120116', 'LE HOANG', '2007-12-03', 'Nam', 'CNTT'),
('26120128', 'PHAM GIA HUNG', '2008-04-27', 'Nam', 'CNTT'),
('26120143', 'NGUYEN TRAN ANH HUY', '2008-08-06', 'Nam', 'CNTT'),
('26120151', 'NGUYEN NHAT BINH', '2008-02-14', 'Nu', 'CNTT');


-- =========================================
-- 3. DU LIEU DIEM_RL
-- =========================================

INSERT INTO DIEM_RL
(LoaiHoatDong, DiemCong, MoTa)
VALUES
('Van hoa', 3, 'Tham gia cac hoat dong van hoa van nghe'),
('Hoc thuat', 5, 'Tham gia cac cuoc thi hoc thuat'),
('The thao', 5, 'Tham gia cac giai thi dau the thao'),
('Tinh nguyen', 5, 'Tham gia cac chien dich tinh nguyen');


-- =========================================
-- 4. DU LIEU REN_LUYEN
-- =========================================

INSERT INTO REN_LUYEN
(MSSV, TenHoatDong, NgayThamGia, LoaiHoatDong)
VALUES

-- HO VIET DUNG
('26120075', 'Dem nhac Acoustic', '2026-10-15', 'Van hoa'),
('26120075', 'Giai the thao cap Truong FITUS', '2026-10-20', 'The thao'),
('26120075', 'Chien dich 5 ngay tinh nguyen', '2026-07-20', 'Tinh nguyen'),

-- TO NHAT DUY
('26120085', 'Dem nhac Acoustic', '2026-10-15', 'Van hoa'),
('26120085', 'Ngay hoi van hoa FITUS', '2026-11-10', 'Van hoa'),
('26120085', 'Ky thi lap trinh ICPC', '2026-11-22', 'Hoc thuat'),
('26120085', 'Ky thi Olympic Sinh vien', '2026-11-23', 'Hoc thuat'),
('26120085', 'Giai the thao cap Truong FITUS', '2026-10-20', 'The thao'),
('26120085', 'Hoi thao Sinh vien DHQG-HCM', '2026-11-05', 'The thao'),
('26120085', 'Chien dich 5 ngay tinh nguyen', '2026-07-20', 'Tinh nguyen'),

-- TRUONG KHANH DUY
('26120088', 'Ky thi lap trinh ICPC', '2026-11-22', 'Hoc thuat'),
('26120088', 'Hoi thao Sinh vien DHQG-HCM', '2026-11-05', 'The thao'),

-- NGUYEN HOANG LONG HAI
('26120092', 'Dem nhac Acoustic', '2026-10-15', 'Van hoa'),
('26120092', 'Ky thi Olympic Sinh vien', '2026-11-23', 'Hoc thuat'),
('26120092', 'Chien dich 5 ngay tinh nguyen', '2026-07-20', 'Tinh nguyen'),

-- DANG HOANG HIEP
('26120102', 'Dem nhac Acoustic', '2026-10-15', 'Van hoa'),
('26120102', 'Ngay hoi van hoa FITUS', '2026-11-10', 'Van hoa'),
('26120102', 'Ky thi lap trinh ICPC', '2026-11-22', 'Hoc thuat'),
('26120102', 'Giai the thao cap Truong FITUS', '2026-10-20', 'The thao'),
('26120102', 'Chien dich 5 ngay tinh nguyen', '2026-07-20', 'Tinh nguyen'),

-- HO HUY HOANG
-- Khong co hoat dong nao

-- LE HOANG
('26120116', 'Ngay hoi van hoa FITUS', '2026-11-10', 'Van hoa'),
('26120116', 'Ky thi Olympic Sinh vien', '2026-11-23', 'Hoc thuat'),
('26120116', 'Giai the thao cap Truong FITUS', '2026-10-20', 'The thao'),

-- PHAM GIA HUNG
('26120128', 'Ky thi lap trinh ICPC', '2026-11-22', 'Hoc thuat'),
('26120128', 'Ky thi Olympic Sinh vien', '2026-11-23', 'Hoc thuat'),
('26120128', 'Hoi thao Sinh vien DHQG-HCM', '2026-11-05', 'The thao'),
('26120128', 'Chien dich 5 ngay tinh nguyen', '2026-07-20', 'Tinh nguyen'),

-- NGUYEN TRAN ANH HUY
('26120143', 'Dem nhac Acoustic', '2026-10-15', 'Van hoa'),
('26120143', 'Ngay hoi van hoa FITUS', '2026-11-10', 'Van hoa'),
('26120143', 'Giai the thao cap Truong FITUS', '2026-10-20', 'The thao'),
('26120143', 'Hoi thao Sinh vien DHQG-HCM', '2026-11-05', 'The thao'),

-- NGUYEN NHAT BINH
('26120151', 'Dem nhac Acoustic', '2026-10-15', 'Van hoa'),
('26120151', 'Ky thi lap trinh ICPC', '2026-11-22', 'Hoc thuat'),
('26120151', 'Ky thi Olympic Sinh vien', '2026-11-23', 'Hoc thuat'),
('26120151', 'Chien dich 5 ngay tinh nguyen', '2026-07-20', 'Tinh nguyen');


-- =========================================
-- 5. DU LIEU HOC_PHAN
-- =========================================

INSERT INTO HOC_PHAN
(MaHP, TenMonHoc, SoTinChi)
VALUES
('BAA00021', 'The duc 1', 3),
('CSC00004', 'Nhap mon Cong nghe Thong tin', 5),
('CSC10012', 'Co so lap trinh', 5),
('MTH00021', 'Vi tich phan 1', 5),
('MTH00045', 'Toan roi rac', 5);


-- =========================================
-- 6. DU LIEU PHAN_CONG
-- =========================================

INSERT INTO PHAN_CONG
(MaHP, TenGiangVien)
VALUES
-- NHAP MON CONG NGHE THONG TIN
('CSC00004', 'PHAM MINH HOANG'),
('CSC00004', 'TRAN THAI SON'),

-- CO SO LAP TRINH
('CSC10012', 'NGUYEN MINH HUY'),
('CSC10012', 'HO TUAN THANH'),
('CSC10012', 'TRUONG TOAN THINH'),

-- VI TICH PHAN 1
('MTH00021', 'PHAN THI PHUONG'),
('MTH00021', 'DANG XUAN MAI'),

-- TOAN ROI RAC
('MTH00045', 'HOP LE VAN'),
('MTH00045', 'VU DUC TRI');

-- The duc 1 chua co thong tin giang vien trong anh.


-- =========================================
-- 7. DU LIEU DIEM
-- Diem chuyen can toi da 1
-- Diem GK va CK tren thang 10
-- =========================================

INSERT INTO DIEM
(MaHP, MSSV, DiemChuyenCan, DiemGK, DiemCK)
VALUES

-- HO VIET DUNG
('BAA00021', '26120075', 0.80, 8.00, 8.50),
('CSC00004', '26120075', 0.90, 8.50, 8.00),
('CSC10012', '26120075', 0.80, 8.00, 8.50),
('MTH00021', '26120075', 0.70, 7.50, 8.00),
('MTH00045', '26120075', 0.80, 7.00, 8.00),

-- TO NHAT DUY
('BAA00021', '26120085', 0.90, 9.00, 9.00),
('CSC00004', '26120085', 0.90, 9.00, 9.50),
('CSC10012', '26120085', 0.90, 9.00, 9.00),
('MTH00021', '26120085', 0.80, 9.50, 9.00),
('MTH00045', '26120085', 0.90, 9.00, 8.50),

-- TRUONG KHANH DUY
('BAA00021', '26120088', 0.80, 8.50, 8.00),
('CSC00004', '26120088', 0.70, 7.50, 8.00),
('CSC10012', '26120088', 0.70, 7.00, 7.50),
('MTH00021', '26120088', 0.70, 7.00, 7.50),
('MTH00045', '26120088', 0.80, 7.50, 7.00),

-- NGUYEN HOANG LONG HAI
('BAA00021', '26120092', 0.80, 8.50, 8.00),
('CSC00004', '26120092', 0.80, 8.00, 8.50),
('CSC10012', '26120092', 0.80, 8.00, 8.00),
('MTH00021', '26120092', 0.70, 8.00, 8.50),
('MTH00045', '26120092', 0.70, 7.50, 8.00),

-- DANG HOANG HIEP
('BAA00021', '26120102', 1.00, 9.00, 9.50),
('CSC00004', '26120102', 0.90, 9.50, 9.00),
('CSC10012', '26120102', 1.00, 9.00, 9.50),
('MTH00021', '26120102', 0.90, 9.00, 9.50),
('MTH00045', '26120102', 0.90, 8.50, 9.00),

-- HO HUY HOANG
('BAA00021', '26120115', 0.60, 7.00, 7.50),
('CSC00004', '26120115', 0.60, 6.50, 7.00),
('CSC10012', '26120115', 0.60, 6.00, 6.50),
('MTH00021', '26120115', 0.50, 6.00, 6.50),
('MTH00045', '26120115', 0.50, 6.50, 6.00),

-- LE HOANG
('BAA00021', '26120116', 0.80, 8.00, 8.50),
('CSC00004', '26120116', 0.80, 8.00, 8.00),
('CSC10012', '26120116', 0.80, 8.00, 8.50),
('MTH00021', '26120116', 0.70, 7.50, 8.00),
('MTH00045', '26120116', 0.70, 7.00, 7.50),

-- PHAM GIA HUNG
('BAA00021', '26120128', 0.90, 8.50, 9.00),
('CSC00004', '26120128', 0.90, 9.00, 8.50),
('CSC10012', '26120128', 0.90, 8.50, 9.00),
('MTH00021', '26120128', 0.90, 8.50, 8.50),
('MTH00045', '26120128', 0.80, 8.00, 8.50),

-- NGUYEN TRAN ANH HUY
('BAA00021', '26120143', 0.80, 8.00, 8.50),
('CSC00004', '26120143', 0.80, 7.50, 8.00),
('CSC10012', '26120143', 0.80, 7.00, 7.50),
('MTH00021', '26120143', 0.80, 8.00, 8.00),
('MTH00045', '26120143', 0.70, 7.50, 7.00),

-- NGUYEN NHAT BINH
('BAA00021', '26120151', 0.90, 9.00, 9.50),
('CSC00004', '26120151', 0.90, 9.50, 9.00),
('CSC10012', '26120151', 0.90, 9.00, 9.50),
('MTH00021', '26120151', 0.80, 9.50, 9.00),
('MTH00045', '26120151', 0.80, 9.00, 8.50);