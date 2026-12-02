
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from database.connection import get_server_connection


class AddStudentWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Them sinh vien")
        self.window.geometry("500x450")
        self.window.resizable(False, False)

        self.entries = {}

        self.create_widgets()

        self.window.transient(parent)
        self.window.grab_set()

    # =================================
    # CREATE FORM
    # =================================

    def create_widgets(self):

        tk.Label(
            self.window,
            text="Thêm thông tin sinh viên",
            font=("Arial", 18, "bold")
        ).pack(pady=25)

        fields = [
            ("MSSV", "mssv"),
            ("Họ và tên", "hoten"),
            ("Ngày sinh (YYYY-MM-DD)", "ngaysinh"),
            ("Giới tính", "gioitinh"),
            ("Khóa", "khoa")
        ]

        for label, key in fields:

            frame = tk.Frame(self.window)
            frame.pack(pady=8)

            tk.Label(
                frame,
                text=label,
                width=23,
                anchor="w"
            ).pack(side="left")

            entry = tk.Entry(frame, width=28)
            entry.pack(side="left")

            self.entries[key] = entry

        tk.Button(
            self.window,
            text="Thêm sinh viên",
            width=25,
            height=2,
            command=self.add_student
        ).pack(pady=25)

    # =================================
    # VALIDATE INPUT
    # =================================

    def validate_input(self):

        mssv = self.entries["mssv"].get().strip()
        hoten = self.entries["hoten"].get().strip()
        ngaysinh = self.entries["ngaysinh"].get().strip()
        gioitinh = self.entries["gioitinh"].get().strip()
        khoa = self.entries["khoa"].get().strip()

        # Kiem tra rong
        if not all([mssv, hoten, ngaysinh, gioitinh, khoa]):
            messagebox.showwarning(
                "Input Error",
                "Vui long dien day du thong tin!",
                parent=self.window
            )
            return None

        # Kiem tra do dai
        if len(mssv) > 8:
            messagebox.showwarning(
                "Input Error",
                "MSSV tối đa 8 ký tự!",
                parent=self.window
            )
            return None

        if len(hoten) > 50:
            messagebox.showwarning(
                "Input Error",
                "Họ và tên có tối đa 50 ký tự!",
                parent=self.window
            )
            return None

        if len(gioitinh) > 3:
            messagebox.showwarning(
                "Input Error",
                "Giới tính tối đa 3 ký tự!",
                parent=self.window
            )
            return None

        if len(khoa) > 9:
            messagebox.showwarning(
                "Input Error",
                "Khóa tối đa 9 ký tự!",
                parent=self.window
            )
            return None

        # Kiem tra dinh dang ngay sinh
        try:
            datetime.strptime(ngaysinh, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Input Error",
                "Ngày sinh không hợp lệ: YYYY-MM-DD",
                parent=self.window
            )
            return None

        return mssv, hoten, ngaysinh, gioitinh, khoa

    # =================================
    # INSERT INTO DATABASE
    # =================================

    def add_student(self):

        student = self.validate_input()

        if student is None:
            return

        mssv, hoten, ngaysinh, gioitinh, khoa = student

        db = None
        cursor = None

        try:

            db = get_server_connection()
            cursor = db.cursor()

            # Kiem tra MSSV da ton tai
            cursor.execute("""
                SELECT MSSV
                FROM student_management.SINH_VIEN
                WHERE MSSV = %s
            """, (mssv,))

            if cursor.fetchone() is not None:
                messagebox.showerror(
                    "Database Error",
                    "Sinh viên đã tồn tại!",
                    parent=self.window
                )
                return

            # Them sinh vien
            cursor.execute("""
                INSERT INTO student_management.SINH_VIEN
                (MSSV, HoVaTen, Ngaysinh, Gioitinh, Khoa)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                mssv,
                hoten,
                ngaysinh,
                gioitinh,
                khoa
            ))

            db.commit()

            messagebox.showinfo(
                "Success",
                "Thêm thông tin sinh viên thành công!",
                parent=self.window
            )

            self.window.destroy()

        except Exception as error:

            if db and db.is_connected():
                db.rollback()

            messagebox.showerror(
                "Database Error",
                str(error),
                parent=self.window
            )

        finally:

            if cursor:
                cursor.close()

            if db and db.is_connected():
                db.close()


# =================================
# OPEN ADD STUDENT WINDOW
# =================================

def open_add_student_window(parent):
    AddStudentWindow(parent)
