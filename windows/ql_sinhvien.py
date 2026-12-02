
import tkinter as tk
from tkinter import messagebox

from database.connection import get_server_connection


class StudentManagement(tk.Frame):

    # Initialize
    def __init__(self, parent, show_screen):
        super().__init__(parent)

        self.show_screen = show_screen

        self.create_menu()

    # Tao menu
    def create_menu(self):

        tk.Label(
            self,
            text="Quan li sinh vien",
            font=("Arial", 22, "bold")
        ).pack(pady=40)

        # Button add student
        tk.Button(
            self,
            text="THEM THONG TIN SINH VIEN",
            width=35,
            height=2,
            command=self.add_student_window
        ).pack(pady=10)

        # Button show info student
        tk.Button(
            self,
            text="HIEN THONG TIN SINH VIEN",
            width=35,
            height=2,
            state="disabled"
        ).pack(pady=10)

        # Button delete student
        tk.Button(
            self,
            text="XOA THONG TIN SINH VIEN",
            width=35,
            height=2,
            state="disabled"
        ).pack(pady=10)

        # Button back
        tk.Button(
            self,
            text="BACK",
            width=20,
            height=2,
            command=self.back_to_menu
        ).pack(pady=30)

    # =================================
    # BACK TO MENU
    # =================================

    def back_to_menu(self):
        self.show_screen("MENU")

    # =================================
    # ADD STUDENT
    # =================================

    def add_student_window(self):

        add_window = tk.Toplevel(self.winfo_toplevel())

        add_window.title("Them sinh vien")
        add_window.geometry("450x400")
        add_window.resizable(False, False)

        tk.Label(
            add_window,
            text="THEM THONG TIN SINH VIEN",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        fields = [
            ("MSSV", "mssv"),
            ("Ho va ten", "hoten"),
            ("Ngay sinh (YYYY-MM-DD)", "ngaysinh"),
            ("Gioi tinh", "gioitinh"),
            ("Khoa", "khoa")
        ]

        entries = {}

        for label, key in fields:

            frame = tk.Frame(add_window)
            frame.pack(pady=5)

            tk.Label(
                frame,
                text=label,
                width=23,
                anchor="w"
            ).pack(side="left")

            entry = tk.Entry(frame, width=25)
            entry.pack(side="left")

            entries[key] = entry

        tk.Button(
            add_window,
            text="THEM SINH VIEN",
            width=25,
            command=lambda: self.add_student(entries, add_window)
        ).pack(pady=20)

    # =================================
    # INSERT INTO DATABASE
    # =================================

    def add_student(self, entries, window):

        mssv = entries["mssv"].get().strip()
        hoten = entries["hoten"].get().strip()
        ngaysinh = entries["ngaysinh"].get().strip()
        gioitinh = entries["gioitinh"].get().strip()
        khoa = entries["khoa"].get().strip()

        # Kiem tra du lieu
        if not mssv or not hoten:
            messagebox.showwarning(
                "Notice",
                "MSSV va Ho ten khong duoc de trong!",
                parent=window
            )
            return

        if len(mssv) > 8 or len(hoten) > 50:
            messagebox.showwarning(
                "Notice",
                "MSSV toi da 8 ky tu, Ho ten toi da 50 ky tu!",
                parent=window
            )
            return

        if len(gioitinh) > 3 or len(khoa) > 9:
            messagebox.showwarning(
                "Notice",
                "Gioi tinh toi da 3 ky tu, Khoa toi da 9 ky tu!",
                parent=window
            )
            return

        db = None
        cursor = None

        try:

            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("""
                INSERT INTO student_management.SINH_VIEN
                (MSSV, HoVaTen, Ngaysinh, Gioitinh, Khoa)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                mssv,
                hoten,
                ngaysinh or None,
                gioitinh or None,
                khoa or None
            ))

            db.commit()

            messagebox.showinfo(
                "Success",
                "Them sinh vien thanh cong!",
                parent=window
            )

            window.destroy()

        except Exception as error:

            if db and db.is_connected():
                db.rollback()

            messagebox.showerror(
                "Database Error",
                str(error),
                parent=window
            )

        finally:

            if cursor:
                cursor.close()

            if db and db.is_connected():
                db.close()
