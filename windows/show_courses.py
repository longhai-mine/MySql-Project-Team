
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class ShowCoursesWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Danh sách học phần")
        self.window.geometry("850x500")
        self.window.resizable(True, True)

        self.create_widgets()

        self.window.transient(parent)
        self.window.grab_set()

        self.load_courses()

    # Tạo giao diện
    def create_widgets(self):

        tk.Label(
            self.window,
            text="DANH SÁCH HỌC PHẦN",
            font=("Arial", 20, "bold")
        ).pack(pady=25)

        # Khung chứa bảng
        table_frame = tk.Frame(self.window)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        columns = (
            "MaHP",
            "TenMonHoc",
            "SoTinChi"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        # Tiêu đề cột
        self.tree.heading("MaHP", text="Mã học phần")
        self.tree.heading("TenMonHoc", text="Tên môn học")
        self.tree.heading("SoTinChi", text="Số tín chỉ")

        # Độ rộng cột
        self.tree.column(
            "MaHP",
            width=150,
            anchor="center"
        )

        self.tree.column(
            "TenMonHoc",
            width=400,
            anchor="w"
        )

        self.tree.column(
            "SoTinChi",
            width=150,
            anchor="center"
        )

        # Thanh cuộn
        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar_y.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar_y.pack(
            side="right",
            fill="y"
        )

        # Nút làm mới
        tk.Button(
            self.window,
            text="LÀM MỚI",
            width=20,
            height=2,
            command=self.load_courses
        ).pack(pady=15)

    # Xóa dữ liệu cũ
    def clear_table(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

    # Truy vấn danh sách học phần
    def load_courses(self):

        self.clear_table()

        db = None
        cursor = None

        try:

            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("""
                SELECT MaHP, TenMonHoc, SoTinChi
                FROM student_management.HOC_PHAN
                ORDER BY MaHP
            """)

            courses = cursor.fetchall()

            for course in courses:

                self.tree.insert(
                    "",
                    "end",
                    values=course
                )

            if not courses:
                messagebox.showinfo(
                    "Thông báo",
                    "Chưa có học phần nào trong database!",
                    parent=self.window
                )

        except Exception as error:

            messagebox.showerror(
                "Lỗi cơ sở dữ liệu",
                str(error),
                parent=self.window
            )

        finally:

            if cursor:
                cursor.close()

            if db and db.is_connected():
                db.close()


# Mở cửa sổ danh sách học phần
def open_show_courses_window(parent):
    ShowCoursesWindow(parent)
