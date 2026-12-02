import tkinter as tk
from screens.ui import BG, WHITE, NAVY, MUTED, BLUE, BORDER, page_header, action_button

from windows.add_student import open_add_student_window
from windows.show_student import open_show_student_window
from windows.delete_student import open_delete_student_window
from windows.list_student import open_list_student_window


class StudentManagement(tk.Frame):
    def __init__(self, parent, show_screen):
        super().__init__(parent, bg=BG)
        self.show_screen = show_screen
        self.create_widgets()

    def create_widgets(self):
        page_header(
            self, "Quản lí sinh viên",
            "Quản lí hồ sơ sinh viên và tra cứu thông tin cá nhân.",
            lambda: self.show_screen("MENU")
        )

        area = tk.Frame(self, bg=BG)
        area.pack(fill="both", expand=True, padx=34, pady=12)

        tk.Label(area, text="Hồ sơ sinh viên", bg=BG, fg=NAVY,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 12))

        actions = [
            ("Thêm thông tin sinh viên", "Nhập và lưu hồ sơ sinh viên mới.",
             self.add_student_window, True),
            ("Tra cứu thông tin sinh viên", "Xem thông tin chi tiết của một sinh viên.",
             self.show_student, False),
            ("Danh sách toàn bộ sinh viên", "Hiển thị danh sách và các trường thông tin sinh viên.",
             self.list_student, False),
            ("Xóa thông tin sinh viên", "Xóa hồ sơ sinh viên theo chức năng hiện có.",
             self.delete_student, False),
        ]
        for i, (title, desc, command, accent) in enumerate(actions):
            card = action_button(area, title, desc, command, accent)
            card.configure(height=92)
            card.pack(fill="x", pady=6)

    def add_student_window(self):
        open_add_student_window(self.winfo_toplevel())

    def show_student(self):
        open_show_student_window(self.winfo_toplevel())

    def list_student(self):
        open_list_student_window(self.winfo_toplevel())

    def delete_student(self):
        open_delete_student_window(self.winfo_toplevel())
