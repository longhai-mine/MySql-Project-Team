
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class ShowTrainingWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Tra cứu hoạt động rèn luyện")
        self.window.geometry("1100x600")
        self.window.resizable(True, True)

        self.create_widgets()

        self.window.transient(parent)
        self.window.grab_set()

        self.load_training_data()

    # Tạo giao diện
    def create_widgets(self):

        tk.Label(
            self.window,
            text="Danh sách hoạt động rèn luyện",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        # Khung chứa bảng dữ liệu
        table_frame = tk.Frame(self.window)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        columns = (
            "MSSV",
            "HoVaTen",
            "TenHoatDong",
            "NgayThamGia",
            "LoaiHoatDong",
            "DiemCong"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        # Tiêu đề các cột
        headings = {
            "MSSV": "MSSV",
            "HoVaTen": "Họ và tên",
            "TenHoatDong": "Tên hoạt động",
            "NgayThamGia": "Ngày tham gia",
            "LoaiHoatDong": "Loại hoạt động",
            "DiemCong": "Điểm cộng"
        }

        for column, heading in headings.items():
            self.tree.heading(
                column,
                text=heading
            )

        # Độ rộng các cột
        self.tree.column("MSSV", width=100, anchor="center")
        self.tree.column("HoVaTen", width=180, anchor="w")
        self.tree.column("TenHoatDong", width=250, anchor="w")
        self.tree.column("NgayThamGia", width=120, anchor="center")
        self.tree.column("LoaiHoatDong", width=130, anchor="center")
        self.tree.column("DiemCong", width=90, anchor="center")

        # Thanh cuộn dọc
        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        # Thanh cuộn ngang
        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Nút tải lại dữ liệu
        tk.Button(
            self.window,
            text="LÀM MỚI",
            width=20,
            height=2,
            command=self.load_training_data
        ).pack(pady=15)

    # Xóa dữ liệu cũ
    def clear_table(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

    # Truy vấn hoạt động rèn luyện
    def load_training_data(self):

        self.clear_table()

        db = None
        cursor = None

        try:

            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("""
                SELECT
                    SV.MSSV,
                    SV.HoVaTen,
                    RL.TenHoatDong,
                    RL.NgayThamGia,
                    RL.LoaiHoatDong,
                    DRL.DiemCong
                FROM student_management.SINH_VIEN SV
                JOIN student_management.REN_LUYEN RL
                    ON SV.MSSV = RL.MSSV
                JOIN student_management.DIEM_RL DRL
                    ON RL.LoaiHoatDong = DRL.LoaiHoatDong
                ORDER BY SV.MSSV, RL.TenHoatDong
            """)

            results = cursor.fetchall()

            for row in results:

                mssv, hoten, ten_hd, ngay, loai_hd, diem = row

                if ngay:
                    ngay = ngay.strftime("%Y-%m-%d")

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        mssv,
                        hoten,
                        ten_hd,
                        ngay,
                        loai_hd,
                        diem
                    )
                )

            if not results:
                messagebox.showinfo(
                    "Thông báo",
                    "Chưa có dữ liệu hoạt động rèn luyện!",
                    parent=self.window
                )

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


# Mở cửa sổ tra cứu hoạt động
def open_show_training_window(parent):
    ShowTrainingWindow(parent)
