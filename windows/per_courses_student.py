
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class PerCoursesStudentWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Tra cứu điểm học phần sinh viên")
        self.window.geometry("1250x600")
        self.window.resizable(True, True)

        self.create_widgets()

    def create_widgets(self):

        # Tiêu đề
        tk.Label(
            self.window,
            text="TRA CỨU ĐIỂM HỌC PHẦN SINH VIÊN",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # Frame nhập MSSV
        search_frame = tk.Frame(self.window)
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Nhập MSSV:",
            font=("Arial", 11)
        ).pack(side="left", padx=5)

        self.mssv_entry = tk.Entry(
            search_frame,
            width=25,
            font=("Arial", 11)
        )
        self.mssv_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="TÌM KIẾM",
            command=self.search_student
        ).pack(side="left", padx=5)

        # Frame chứa bảng
        table_frame = tk.Frame(self.window)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Các cột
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
        headers = {
            "MSSV": "MSSV",
            "HoVaTen": "Họ và tên",
            "MaHP": "Mã học phần",
            "TenMonHoc": "Tên môn học",
            "DiemChuyenCan": "Điểm chuyên cần",
            "DiemGK": "Điểm giữa kỳ",
            "DiemCK": "Điểm cuối kỳ",
            "TongDiemMon": "Tổng điểm môn"
        }

        for column, text in headers.items():
            self.tree.heading(column, text=text)

        # Độ rộng cột
        widths = {
            "MSSV": 110,
            "HoVaTen": 180,
            "MaHP": 110,
            "TenMonHoc": 200,
            "DiemChuyenCan": 130,
            "DiemGK": 110,
            "DiemCK": 110,
            "TongDiemMon": 120
        }

        for column, width in widths.items():
            self.tree.column(
                column,
                width=width,
                anchor="center"
            )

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

        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Số lượng học phần
        self.count_label = tk.Label(
            self.window,
            text="Tổng số học phần: 0",
            font=("Arial", 11)
        )
        self.count_label.pack(pady=5)

        # Nút làm mới
        tk.Button(
            self.window,
            text="LÀM MỚI",
            width=15,
            command=self.clear_data
        ).pack(pady=10)

    def search_student(self):

        mssv = self.mssv_entry.get().strip()

        if not mssv:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng nhập MSSV!",
                parent=self.window
            )
            return

        db = None
        cursor = None

        try:
            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("USE student_management")

            cursor.execute("""
                SELECT
                    SV.MSSV,
                    SV.HoVaTen,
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

                WHERE SV.MSSV = %s

                ORDER BY SV.MSSV, HP.MaHP
            """, (mssv,))

            courses = cursor.fetchall()

            # Xóa dữ liệu cũ
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Hiển thị dữ liệu
            for course in courses:
                self.tree.insert(
                    "",
                    "end",
                    values=course
                )

            self.count_label.config(
                text=f"Tổng số học phần: {len(courses)}"
            )

            if not courses:
                messagebox.showinfo(
                    "Thông báo",
                    "Không tìm thấy dữ liệu học phần cho MSSV này!",
                    parent=self.window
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

    def clear_data(self):

        self.mssv_entry.delete(0, tk.END)

        for item in self.tree.get_children():
            self.tree.delete(item)

        self.count_label.config(
            text="Tổng số học phần: 0"
        )


# Hàm mở cửa sổ
def open_per_courses_student_window(parent):

    PerCoursesStudentWindow(parent)
