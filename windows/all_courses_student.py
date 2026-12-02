
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class AllCoursesStudentWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Toàn bộ điểm học phần sinh viên")
        self.window.geometry("1250x600")
        self.window.resizable(True, True)

        self.create_widgets()
        self.load_courses()

    def create_widgets(self):

        # Tiêu đề
        tk.Label(
            self.window,
            text="TOÀN BỘ ĐIỂM HỌC PHẦN SINH VIÊN",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # Frame chứa bảng
        table_frame = tk.Frame(self.window)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Khai báo các cột
        columns = (
            "MSSV",
            "HoVaTen",
            "MaHP",
            "TenMonHoc",
            "DiemChuyenCan",
            "DiemGK",
            "DiemCK",
            "TongDiemMon"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Tiêu đề cột
        self.tree.heading("MSSV", text="MSSV")
        self.tree.heading("HoVaTen", text="Họ và tên")
        self.tree.heading("MaHP", text="Mã học phần")
        self.tree.heading("TenMonHoc", text="Tên môn học")
        self.tree.heading("DiemChuyenCan", text="Điểm chuyên cần")
        self.tree.heading("DiemGK", text="Điểm giữa kỳ")
        self.tree.heading("DiemCK", text="Điểm cuối kỳ")
        self.tree.heading("TongDiemMon", text="Tổng điểm môn")

        # Độ rộng và căn lề các cột
        self.tree.column("MSSV", width=110, anchor="center")
        self.tree.column("HoVaTen", width=180, anchor="w")
        self.tree.column("MaHP", width=110, anchor="center")
        self.tree.column("TenMonHoc", width=200, anchor="w")
        self.tree.column("DiemChuyenCan", width=130, anchor="center")
        self.tree.column("DiemGK", width=110, anchor="center")
        self.tree.column("DiemCK", width=110, anchor="center")
        self.tree.column("TongDiemMon", width=120, anchor="center")

        # Thanh cuộn dọc
        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        # Thanh cuộn ngang
        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        # Sắp xếp bảng
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Số lượng kết quả
        self.count_label = tk.Label(
            self.window,
            text="Tổng số kết quả: 0",
            font=("Arial", 11)
        )
        self.count_label.pack(pady=5)

        # Nút làm mới
        tk.Button(
            self.window,
            text="LÀM MỚI",
            width=15,
            command=self.load_courses
        ).pack(pady=10)

    def load_courses(self):

        db = None
        cursor = None

        try:
            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("USE student_management")

            # Truy vấn toàn bộ điểm học phần
            cursor.execute("""
                SELECT
                    SV.MSSV,
                    SV.HovaTen,
                    HP.MaHP,
                    HP.TenMonHoc,
                    D.DiemChuyenCan,
                    D.DiemGK,
                    D.DiemCK,

                    ROUND(
                        LEAST(
                            10,
                            D.DiemChuyenCan
                            + D.DiemGK * 0.30
                            + D.DiemCK * 0.70
                        ),
                        2
                    ) AS TongDiemMon

                FROM DIEM D

                JOIN SINH_VIEN SV
                    ON D.MSSV = SV.MSSV

                JOIN HOC_PHAN HP
                    ON D.MaHP = HP.MaHP

                ORDER BY SV.MSSV, HP.MaHP
            """)

            courses = cursor.fetchall()

            # Xóa dữ liệu cũ
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Hiển thị dữ liệu
            for course in courses:

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        course[0],
                        course[1],
                        course[2],
                        course[3],
                        course[4],
                        course[5],
                        course[6],
                        course[7]
                    )
                )

            # Cập nhật số lượng kết quả
            self.count_label.config(
                text=f"Tổng số kết quả: {len(courses)}"
            )

        except Exception as error:

            messagebox.showerror(
                "Lỗi",
                str(error),
                parent=self.window
            )

        finally:

            if cursor:
                cursor.close()

            if db and db.is_connected():
                db.close()


# Hàm mở cửa sổ
def open_all_courses_student_window(parent):

    AllCoursesStudentWindow(parent)
