import tkinter as tk
from screens.ui import BG, NAVY, MUTED, page_header, action_button

from windows.show_courses import open_show_courses_window
from windows.all_courses_student import open_all_courses_student_window
from windows.giangvien_courses import open_giangvien_courses_window
from windows.show_training import open_show_training_window
from windows.student_renluyen import open_student_renluyen_window


class GeneralInfo(tk.Frame):
    def __init__(self, parent, show_screen):
        super().__init__(parent, bg=BG)
        self.show_screen = show_screen
        self.create_widgets()

    def create_widgets(self):
        page_header(
            self, "Thông tin chung",
            "Các bảng tra cứu tổng hợp. Những mục tại đây không yêu cầu nhập MSSV.",
            lambda: self.show_screen("MENU")
        )

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=34, pady=10)

        tk.Label(body, text="Học phần và kết quả học tập", bg=BG, fg=NAVY,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 8))

        academic = tk.Frame(body, bg=BG)
        academic.pack(fill="x")
        academic_actions = [
            ("Danh sách học phần", "Toàn bộ thông tin học phần.", self.show_courses),
            ("Toàn bộ điểm học phần", "Điểm các học phần của tất cả sinh viên.", self.all_courses_student),
            ("Phân công giảng viên", "Danh sách học phần và giảng viên được phân công.", self.giangvien_courses),
        ]
        for i, (title, desc, command) in enumerate(academic_actions):
            card = action_button(academic, title, desc, command, i == 0)
            card.configure(height=96)
            card.grid(row=0, column=i, sticky="nsew", padx=(0, 8) if i == 0 else 8)

        for i in range(3):
            academic.grid_columnconfigure(i, weight=1)

        tk.Label(body, text="Hoạt động rèn luyện", bg=BG, fg=NAVY,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(24, 8))

        training = tk.Frame(body, bg=BG)
        training.pack(fill="x")
        training_actions = [
            ("Danh sách hoạt động rèn luyện", "Tra cứu các hoạt động đã ghi nhận.", self.show_training),
            ("Tổng điểm rèn luyện sinh viên", "Tổng hợp điểm rèn luyện của toàn bộ sinh viên.", self.student_renluyen),
        ]
        for i, (title, desc, command) in enumerate(training_actions):
            card = action_button(training, title, desc, command)
            card.configure(height=96)
            card.grid(row=0, column=i, sticky="nsew", padx=(0, 8) if i == 0 else 8)
        training.grid_columnconfigure(0, weight=1)
        training.grid_columnconfigure(1, weight=1)

    def show_courses(self):
        open_show_courses_window(self.winfo_toplevel())

    def all_courses_student(self):
        open_all_courses_student_window(self.winfo_toplevel())

    def giangvien_courses(self):
        open_giangvien_courses_window(self.winfo_toplevel())

    def show_training(self):
        open_show_training_window(self.winfo_toplevel())

    def student_renluyen(self):
        open_student_renluyen_window(self.winfo_toplevel())
