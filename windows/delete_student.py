
import tkinter as tk
from tkinter import messagebox

from database.connection import get_server_connection


class DeleteStudentWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Xóa sinh viên")
        self.window.geometry("500x600")
        self.window.resizable(False, False)

        self.create_widgets()

        self.window.transient(parent)
        self.window.grab_set()

    # Tạo giao diện
    def create_widgets(self):

        tk.Label(
            self.window,
            text="Xóa thông tin sinh viên",
            font=("Arial", 18, "bold")
        ).pack(pady=25)

        frame = tk.Frame(self.window)
        frame.pack(pady=15)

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

        tk.Button(
            self.window,
            text="TÌM SINH VIÊN",
            width=20,
            height=2,
            command=self.search_student
        ).pack(pady=10)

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

    # Xóa thông tin cũ
    def clear_result(self):

        for widget in self.result_frame.winfo_children():
            widget.destroy()

    # Tìm kiếm sinh viên
    def search_student(self):

        mssv = self.entry_mssv.get().strip()

        self.clear_result()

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
                pady=7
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
                pady=7
            )

        # Nút xác nhận xóa
        tk.Button(
            self.result_frame,
            text="XÁC NHẬN XÓA SINH VIÊN",
            width=25,
            height=2,
            command=lambda: self.confirm_delete(mssv)
        ).grid(
            row=5,
            column=0,
            columnspan=2,
            pady=15
        )

    # Xác nhận xóa
    def confirm_delete(self, mssv):

        confirm = messagebox.askyesno(
            "Xác nhận xóa",
            f"Bạn có chắc chắn muốn xóa sinh viên {mssv} không?",
            parent=self.window
        )

        if confirm:
            self.delete_student(mssv)

    # Xóa sinh viên khỏi database
    def delete_student(self, mssv):

        db = None
        cursor = None

        try:

            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("""
                DELETE FROM student_management.SINH_VIEN
                WHERE MSSV = %s
            """, (mssv,))

            if cursor.rowcount == 0:
                messagebox.showerror(
                    "Lỗi",
                    "Sinh viên không còn tồn tại!",
                    parent=self.window
                )
                return

            db.commit()

            messagebox.showinfo(
                "Thành công",
                "Xóa sinh viên thành công!",
                parent=self.window
            )

            self.window.destroy()

        except Exception as error:

            if db and db.is_connected():
                db.rollback()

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


# Mở cửa sổ xóa sinh viên
def open_delete_student_window(parent):
    DeleteStudentWindow(parent)
