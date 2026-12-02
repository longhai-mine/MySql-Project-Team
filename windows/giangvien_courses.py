
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class GiangVienCoursesWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Phân công giảng viên")
        self.window.geometry("850x500")
        self.window.resizable(True, True)

        self.create_widgets()
        self.load_courses()

    def create_widgets(self):

        # Tiêu đề
        tk.Label(
            self.window,
            text="DANH SÁCH PHÂN CÔNG GIẢNG VIÊN",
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
            "MaHP",
            "TenMonHoc",
            "TenGiangVien"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Tiêu đề cột
        self.tree.heading("MaHP", text="Mã học phần")
        self.tree.heading("TenMonHoc", text="Tên môn học")
        self.tree.heading("TenGiangVien", text="Tên giảng viên")

        # Độ rộng cột
        self.tree.column(
            "MaHP",
            width=150,
            anchor="center"
        )

        self.tree.column(
            "TenMonHoc",
            width=300,
            anchor="w"
        )

        self.tree.column(
            "TenGiangVien",
            width=250,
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

        # Sắp xếp bảng
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Số lượng kết quả
        self.count_label = tk.Label(
            self.window,
            text="Tổng số phân công: 0",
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

            # Truy vấn phân công giảng viên
            cursor.execute("""
                SELECT
                    HP.MaHP,
                    HP.TenMonHoc,
                    PC.TenGiangVien
                FROM PHAN_CONG PC
                JOIN HOC_PHAN HP
                    ON PC.MaHP = HP.MaHP
                ORDER BY HP.MaHP, PC.TenGiangVien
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
                        course[2]
                    )
                )

            # Cập nhật số lượng
            self.count_label.config(
                text=f"Tổng số phân công: {len(courses)}"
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
def open_giangvien_courses_window(parent):

    GiangVienCoursesWindow(parent)
