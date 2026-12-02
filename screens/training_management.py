
import tkinter as tk

from windows.show_training import open_show_training_window
from windows.student_renluyen import open_student_renluyen_window


class TrainingManagement(tk.Frame):

    def __init__(self, parent, show_screen):
        super().__init__(parent)

        self.show_screen = show_screen

        self.create_widgets()

    # Tạo giao diện
    def create_widgets(self):

        tk.Label(
            self,
            text="Quản lí hoạt động rèn luyện",
            font=("Arial", 24, "bold")
        ).pack(pady=40)

        # Chức năng 1: Tra cứu hoạt động rèn luyện
        tk.Button(
            self,
            text="Tra cứu hoạt động rèn luyện",
            width=35,
            height=2,
            command=self.show_training
        ).pack(pady=15)

        # Chức năng 2: Tổng điểm rèn luyện sinh viên
        tk.Button(
            self,
            text="Tổng điểm rèn luyện sinh viên",
            width=35,
            height=2,
            command=self.student_renluyen
        ).pack(pady=15)

        # Quay lại Menu
        tk.Button(
            self,
            text="Quay lại",
            width=15,
            height=2,
            command=self.back_to_menu
        ).pack(pady=30)

    # Mở cửa sổ tra cứu hoạt động
    def show_training(self):
        open_show_training_window(self.winfo_toplevel())

    # Mở cửa sổ tổng điểm rèn luyện
    def student_renluyen(self):
        open_student_renluyen_window(self.winfo_toplevel())

    # Quay lại Menu
    def back_to_menu(self):
        self.show_screen("MENU")
