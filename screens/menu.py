import tkinter as tk
from screens.ui import BG, WHITE, NAVY, MUTED, BLUE, BORDER, action_button


class Menu(tk.Frame):
    def __init__(self, parent, show_screen):
        super().__init__(parent, bg=BG)
        self.show_screen = show_screen
        self.create_widgets()

    def create_widgets(self):
        header = tk.Frame(self, bg=NAVY, height=190)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="STUDENT MANAGEMENT SYSTEM",
            bg=NAVY, fg=WHITE, font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", padx=48, pady=(42, 8))
        tk.Label(
            header, text="Hệ thống quản lí thông tin và hoạt động sinh viên",
            bg=NAVY, fg="#CBD5E1", font=("Segoe UI", 11)
        ).pack(anchor="w", padx=50)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=48, pady=28)

        tk.Label(
            body, text="Trang chủ", bg=BG, fg=NAVY,
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")
        tk.Label(
            body, text="Chọn phân hệ bạn muốn sử dụng.",
            bg=BG, fg=MUTED, font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(4, 18))

        grid = tk.Frame(body, bg=BG)
        grid.pack(fill="both", expand=True)

        cards = [
            ("01  Quản lí sinh viên", "Thêm mới, tra cứu, xem danh sách và xóa thông tin sinh viên.",
             lambda: self.show_screen("STUDENT_MANAGEMENT"), True),
            ("02  Thông tin chung", "Xem dữ liệu học phần, điểm, phân công giảng viên và hoạt động rèn luyện.",
             lambda: self.show_screen("GENERAL_INFO"), False),
            ("03  Chức năng", "Xem mô tả các phân hệ và thao tác quản trị cơ sở dữ liệu.",
             lambda: self.show_screen("FUNCTIONS"), False),
            ("04  Thoát", "Đóng ứng dụng quản lí sinh viên.",
             self.quit_application, False),
        ]

        for index, (title, desc, command, accent) in enumerate(cards):
            card = action_button(grid, title, desc, command, accent)
            card.configure(height=118)
            card.grid(row=index // 2, column=index % 2, sticky="nsew",
                      padx=(0, 12) if index % 2 == 0 else (12, 0),
                      pady=(0, 14) if index < 2 else (14, 0))

        grid.grid_columnconfigure(0, weight=1)
        grid.grid_columnconfigure(1, weight=1)
        grid.grid_rowconfigure(0, weight=1)
        grid.grid_rowconfigure(1, weight=1)

        tk.Label(
            body, text="© Student Management System",
            bg=BG, fg="#94A3B8", font=("Segoe UI", 9)
        ).pack(anchor="e", pady=(10, 0))

    def quit_application(self):
        self.winfo_toplevel().destroy()
