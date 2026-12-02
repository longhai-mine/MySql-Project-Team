
import tkinter as tk

from windows.show_courses import open_show_courses_window
from windows.all_courses_student import open_all_courses_student_window
from windows.per_courses_student import open_per_courses_student_window
from windows.giangvien_courses import open_giangvien_courses_window


class CourseManagement(tk.Frame):

    def __init__(self, parent, show_screen):
        super().__init__(parent)

        self.show_screen = show_screen

        self.create_widgets()

    # Tạo giao diện
    def create_widgets(self):

        tk.Label(
            self,
            text="Quản lí học phần",
            font=("Arial", 24, "bold")
        ).pack(pady=40)

        # Truy vấn danh sách học phần
        tk.Button(
            self,
            text="Truy vấn danh sách học phần",
            width=35,
            height=2,
            command=self.show_courses
        ).pack(pady=15) 

        # Tra cứu toàn bộ điểm học phần
        tk.Button(
            self,
            text="Tra cứu toàn bộ điểm học phần sinh viên",
            width=35,
            height=2,
            command=self.all_courses_student
        ).pack(pady=15)

        # Tra cứu điểm học phần theo MSSV
        tk.Button(
            self,
            text="Tra cứu điểm học phần theo MSSV",
            width=35,
            height=2,
            command=self.per_courses_student
        ).pack(pady=15)

        # Tra cứu phân công giảng viên
        tk.Button(
            self,
            text="Tra cứu phân công giảng viên",
            width=35,
            height=2,
            command=self.giangvien_courses
        ).pack(pady=15)

        # Quay lại Menu
        tk.Button(
            self,
            text="Quay lại",
            width=15,
            height=2,
            command=self.back_to_menu
        ).pack(pady=30)

    # Mở cửa sổ danh sách học phần
    def show_courses(self):
        open_show_courses_window(self.winfo_toplevel())

    # Quay lại Menu
    def back_to_menu(self):
        self.show_screen("MENU")

    # Mở cửa sổ toàn bộ điểm học phần
    def all_courses_student(self):
        open_all_courses_student_window(self.winfo_toplevel())

    # per_Stu
    def per_courses_student(self):
        open_per_courses_student_window(self.winfo_toplevel())

    # Mở cửa sổ phân công giảng viên
    def giangvien_courses(self):
        open_giangvien_courses_window(self.winfo_toplevel())
