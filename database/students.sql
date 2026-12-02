
-- =========================================
-- DATABASE: student_management
-- =========================================

USE student_management;


-- =========================================
-- TABLE: SINH_VIEN
-- =========================================

CREATE TABLE IF NOT EXISTS SINH_VIEN (
    MSSV VARCHAR(8) PRIMARY KEY,
    HoVaTen VARCHAR(50),
    Ngaysinh DATE,
    Gioitinh VARCHAR(3),
    Khoa VARCHAR(9)
);


-- =========================================
-- TABLE: DIEM_RL
-- =========================================

CREATE TABLE IF NOT EXISTS DIEM_RL (
    LoaiHoatDong VARCHAR(20) NOT NULL,
    DiemCong INT,
    MoTa VARCHAR(100),
    PRIMARY KEY (LoaiHoatDong)
);


-- =========================================
-- TABLE: HOC_PHAN
-- =========================================

CREATE TABLE IF NOT EXISTS HOC_PHAN (
    MaHP VARCHAR(8) NOT NULL,
    TenMonHoc VARCHAR(40),
    SoTinChi INT,
    PRIMARY KEY (MaHP)
);


-- =========================================
-- TABLE: REN_LUYEN
-- =========================================

CREATE TABLE IF NOT EXISTS REN_LUYEN (
    MSSV VARCHAR(8) NOT NULL,
    TenHoatDong VARCHAR(50) NOT NULL,
    NgayThamGia DATE,
    LoaiHoatDong VARCHAR(20) NOT NULL,

    PRIMARY KEY (MSSV, TenHoatDong),

    FOREIGN KEY (MSSV)
        REFERENCES SINH_VIEN(MSSV),

    FOREIGN KEY (LoaiHoatDong)
        REFERENCES DIEM_RL(LoaiHoatDong)
);


-- =========================================
-- TABLE: DIEM
-- =========================================

CREATE TABLE IF NOT EXISTS DIEM (
    MaHP VARCHAR(8) NOT NULL,
    MSSV VARCHAR(8) NOT NULL,
    DiemChuyenCan DECIMAL(4,2),
    DiemGK DECIMAL(4,2),
    DiemCK DECIMAL(4,2),

    PRIMARY KEY (MaHP, MSSV),

    FOREIGN KEY (MaHP)
        REFERENCES HOC_PHAN(MaHP),

    FOREIGN KEY (MSSV)
        REFERENCES SINH_VIEN(MSSV)
);


-- =========================================
-- TABLE: PHAN_CONG
-- =========================================

CREATE TABLE IF NOT EXISTS PHAN_CONG (
    MaHP VARCHAR(8) NOT NULL,
    TenGiangVien VARCHAR(50) NOT NULL,

    PRIMARY KEY (MaHP, TenGiangVien),

    FOREIGN KEY (MaHP)
        REFERENCES HOC_PHAN(MaHP)
);
