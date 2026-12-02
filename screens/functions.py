import tkinter as tk
from tkinter import messagebox

from screens.ui import BG, WHITE, NAVY, MUTED, BLUE, BLUE_DARK, BORDER, page_header
from windows.createdb import create_database
from windows.cleardb import clear_database


class Functions(tk.Frame):
    def __init__(self, parent, show_screen):
        super().__init__(parent, bg=BG)
        self.show_screen = show_screen
        self.status_var = tk.StringVar(value="Chọn một thao tác quản trị cơ sở dữ liệu.")
        self.create_widgets()

    def create_widgets(self):
        page_header(
            self,
            "Chức năng ứng dụng",
            "Mô tả các phân hệ và quản trị cơ sở dữ liệu.",
            lambda: self.show_screen("MENU")
        )

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=34, pady=(8, 24))

        tk.Label(
            body, text="TỔNG QUAN HỆ THỐNG",
            bg=BG, fg=MUTED, font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(0, 10))

        overview = tk.Frame(body, bg=BG)
        overview.pack(fill="x")

        self.create_info_card(
            overview, "01", "Quản lí sinh viên",
            "Thêm hồ sơ mới, tra cứu thông tin, xem danh sách toàn bộ sinh viên và xóa hồ sơ."
        ).grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=5)

        self.create_info_card(
            overview, "02", "Thông tin chung",
            "Tra cứu toàn bộ học phần, điểm học phần, phân công giảng viên và dữ liệu rèn luyện."
        ).grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=5)

        self.create_info_card(
            overview, "03", "Điều hướng",
            "Sử dụng nút Quay lại trên từng màn hình để trở về trang trước hoặc trang chủ."
        ).grid(row=1, column=0, sticky="nsew", padx=(0, 8), pady=5)

        self.create_info_card(
            overview, "04", "Quản trị dữ liệu",
            "Khởi tạo cơ sở dữ liệu khi thiết lập ứng dụng. Chỉ xóa cơ sở dữ liệu khi thực sự cần thiết."
        ).grid(row=1, column=1, sticky="nsew", padx=(8, 0), pady=5)

        overview.grid_columnconfigure(0, weight=1)
        overview.grid_columnconfigure(1, weight=1)

        tk.Label(
            body, text="QUẢN TRỊ CƠ SỞ DỮ LIỆU",
            bg=BG, fg=NAVY, font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(22, 5))

        tk.Label(
            body,
            text="Các thao tác bên dưới tác động trực tiếp đến database student_management.",
            bg=BG, fg=MUTED, font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(0, 12))

        admin = tk.Frame(body, bg=BG)
        admin.pack(fill="x")

        self.create_admin_action(
            admin,
            "Khởi tạo database",
            "Tạo cơ sở dữ liệu và cấu trúc bảng theo cấu hình của chương trình.",
            "KHỞI TẠO",
            self.create_db,
            accent=True
        ).grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        self.create_admin_action(
            admin,
            "Xóa database",
            "Xóa cơ sở dữ liệu. Toàn bộ dữ liệu hiện có có thể bị mất vĩnh viễn.",
            "XÓA DATABASE",
            self.clear_db,
            accent=False
        ).grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        admin.grid_columnconfigure(0, weight=1)
        admin.grid_columnconfigure(1, weight=1)

        status = tk.Frame(
            body, bg="#EAF0F8",
            highlightthickness=1, highlightbackground=BORDER
        )
        status.pack(fill="x", pady=(14, 0))
        tk.Label(
            status, text="TRẠNG THÁI",
            bg="#EAF0F8", fg=NAVY,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=14, pady=(9, 2))
        tk.Label(
            status, textvariable=self.status_var,
            bg="#EAF0F8", fg=MUTED,
            font=("Segoe UI", 9), wraplength=850, justify="left"
        ).pack(anchor="w", padx=14, pady=(0, 10))

    def create_info_card(self, parent, number, title, description):
        card = tk.Frame(
            parent, bg=WHITE, height=112,
            highlightthickness=1, highlightbackground=BORDER
        )
        card.grid_propagate(False)

        tk.Label(
            card, text=number, bg=WHITE, fg=BLUE,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=16, pady=(12, 2))

        tk.Label(
            card, text=title, bg=WHITE, fg=NAVY,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=16)

        tk.Label(
            card, text=description, bg=WHITE, fg=MUTED,
            font=("Segoe UI", 9), justify="left",
            wraplength=390
        ).pack(anchor="w", padx=16, pady=(5, 10))

        return card

    def create_admin_action(self, parent, title, description, button_text,
                            command, accent=False):
        card = tk.Frame(
            parent, bg=WHITE, height=150,
            highlightthickness=1, highlightbackground=BORDER
        )
        card.grid_propagate(False)

        tk.Label(
            card, text=title, bg=WHITE, fg=NAVY,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=16, pady=(14, 4))

        tk.Label(
            card, text=description, bg=WHITE, fg=MUTED,
            font=("Segoe UI", 9), wraplength=390,
            justify="left"
        ).pack(anchor="w", padx=16)

        button_bg = BLUE if accent else "#B91C1C"
        button_hover = BLUE_DARK if accent else "#991B1B"

        button = tk.Button(
            card,
            text=button_text,
            command=command,
            bg=button_bg,
            fg=WHITE,
            activebackground=button_hover,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            font=("Segoe UI", 9, "bold"),
            padx=16,
            pady=9,
            cursor="hand2"
        )
        button.pack(anchor="w", padx=16, pady=(10, 12))
        return card

    def create_db(self):
        try:
            result = create_database()
            if not isinstance(result, tuple) or len(result) != 2:
                raise RuntimeError(
                    "Hàm create_database() phải trả về (success, message). "
                    "Hãy kiểm tra file windows/createdb.py."
                )

            success, message = result
            self.status_var.set(str(message))

            if success:
                messagebox.showinfo(
                    "Khởi tạo database thành công", str(message), parent=self
                )
            else:
                messagebox.showerror(
                    "Không thể khởi tạo database", str(message), parent=self
                )
        except Exception as error:
            self.status_var.set(f"Khởi tạo database thất bại: {error}")
            messagebox.showerror(
                "Lỗi khởi tạo database",
                f"Không thể thực hiện thao tác.\n\nChi tiết: {error}",
                parent=self
            )

    def clear_db(self):
        confirm = messagebox.askyesno(
            "Xác nhận xóa database",
            "CẢNH BÁO: Thao tác này có thể xóa toàn bộ dữ liệu.\n\n"
            "Bạn chắc chắn muốn xóa database student_management?",
            icon="warning",
            parent=self
        )
        if not confirm:
            self.status_var.set("Đã hủy thao tác xóa database.")
            return

        try:
            result = clear_database()
            if not isinstance(result, tuple) or len(result) != 2:
                raise RuntimeError(
                    "Hàm clear_database() phải trả về (success, message). "
                    "Hãy kiểm tra file windows/cleardb.py."
                )

            success, message = result
            self.status_var.set(str(message))

            if success:
                messagebox.showinfo(
                    "Xóa database thành công", str(message), parent=self
                )
            else:
                messagebox.showerror(
                    "Không thể xóa database", str(message), parent=self
                )
        except Exception as error:
            self.status_var.set(f"Xóa database thất bại: {error}")
            messagebox.showerror(
                "Lỗi xóa database",
                f"Không thể thực hiện thao tác.\n\nChi tiết: {error}",
                parent=self
            )
