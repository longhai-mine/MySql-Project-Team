
import tkinter as tk
from tkinter import messagebox

from database.connection import get_server_connection


class ShowStudentWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Hiển thị thông tin sinh viên")
        self.window.geometry("500x500")
        self.window.resizable(False, False)

        self.create_widgets()

        self.window.transient(parent)
        self.window.grab_set()

    # Tạo giao diện
    def create_widgets(self):

        tk.Label(
            self.window,
            text="Tra cứu thông tin sinh viên",
            font=("Arial", 18, "bold")
        ).pack(pady=25)

        # Nhập MSSV
        frame = tk.Frame(self.window)
        frame.pack(pady=10)

        tk.Label(
            frame,
            text="Nhập MSSV:",
            font=("Arial", 11)
        ).pack(side="left", padx=10)

        self.entry_mssv = tk.Entry(
            frame,
            width=25,
            font=("Arial", 11)
        )
        self.entry_mssv.pack(side="left")

        # Nút tìm kiếm
        tk.Button(
            self.window,
            text="TÌM KIẾM",
            width=20,
            height=2,
            command=self.search_student
        ).pack(pady=10)

        # Khung hiển thị kết quả
        self.result_frame = tk.LabelFrame(
            self.window,
            text="Thông tin sinh viên",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=15
        )
        self.result_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

    # Tìm kiếm sinh viên
    def search_student(self):

        mssv = self.entry_mssv.get().strip()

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

            cursor.execute("""
                SELECT MSSV, HoVaTen, Ngaysinh, Gioitinh, Khoa
                FROM student_management.SINH_VIEN
                WHERE MSSV = %s
            """, (mssv,))

            student = cursor.fetchone()

            if student is None:
                messagebox.showerror(
                    "Không tìm thấy",
                    "Không tìm thấy sinh viên có MSSV này!",
                    parent=self.window
                )
                return

            self.display_student(student)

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

    # Hiển thị thông tin sinh viên
    def display_student(self, student):

        # Xóa thông tin cũ
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        mssv, hoten, ngaysinh, gioitinh, khoa = student

        if ngaysinh:
            ngaysinh = ngaysinh.strftime("%Y-%m-%d")

        information = [
            ("MSSV:", mssv),
            ("Họ và tên:", hoten),
            ("Ngày sinh:", ngaysinh),
            ("Giới tính:", gioitinh),
            ("Khoa:", khoa)
        ]

        for row, (label, value) in enumerate(information):

            tk.Label(
                self.result_frame,
                text=label,
                width=15,
                anchor="w",
                font=("Arial", 11, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                padx=10,
                pady=10
            )

            tk.Label(
                self.result_frame,
                text=str(value) if value is not None else "",
                anchor="w",
                font=("Arial", 11)
            ).grid(
                row=row,
                column=1,
                sticky="w",
                padx=10,
                pady=10
            )


# Mở cửa sổ tra cứu sinh viên
def open_show_student_window(parent):
    ShowStudentWindow(parent)
