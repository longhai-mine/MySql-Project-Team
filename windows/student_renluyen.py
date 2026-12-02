
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class StudentRenLuyenWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Tổng điểm rèn luyện sinh viên")
        self.window.geometry("900x550")
        self.window.resizable(True, True)

        self.create_widgets()
        self.load_students()

    def create_widgets(self):

        # Tiêu đề
        tk.Label(
            self.window,
            text="TỔNG ĐIỂM RÈN LUYỆN SINH VIÊN",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # Frame chứa bảng
        table_frame = tk.Frame(self.window)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Khai báo các cột
        columns = (
            "MSSV",
            "HoVaTen",
            "TongDiemRenLuyen"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Tiêu đề cột
        self.tree.heading("MSSV", text="Mã số sinh viên")
        self.tree.heading("HoVaTen", text="Họ và tên")
        self.tree.heading(
            "TongDiemRenLuyen",
            text="Tổng điểm rèn luyện"
        )

        # Độ rộng các cột
        self.tree.column(
            "MSSV",
            width=150,
            anchor="center"
        )

        self.tree.column(
            "HoVaTen",
            width=350,
            anchor="w"
        )

        self.tree.column(
            "TongDiemRenLuyen",
            width=200,
            anchor="center"
        )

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

        # Sắp xếp bảng
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Tổng số sinh viên
        self.count_label = tk.Label(
            self.window,
            text="Tổng số sinh viên: 0",
            font=("Arial", 11)
        )
        self.count_label.pack(pady=5)

        # Nút làm mới
        tk.Button(
            self.window,
            text="LÀM MỚI",
            width=15,
            command=self.load_students
        ).pack(pady=10)

    def load_students(self):

        db = None
        cursor = None

        try:
            db = get_server_connection()
            cursor = db.cursor()

            cursor.execute("USE student_management")

            # Truy vấn tổng điểm rèn luyện
            cursor.execute("""
                SELECT
                    SV.MSSV,
                    SV.HoVaTen,
                    COALESCE(SUM(DRL.DiemCong), 0) AS TongDiemRenLuyen
                FROM SINH_VIEN SV

                LEFT JOIN REN_LUYEN RL
                    ON SV.MSSV = RL.MSSV

                LEFT JOIN DIEM_RL DRL
                    ON RL.LoaiHoatDong = DRL.LoaiHoatDong

                GROUP BY SV.MSSV, SV.HoVaTen

                ORDER BY SV.MSSV
            """)

            students = cursor.fetchall()

            # Xóa dữ liệu cũ
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Hiển thị dữ liệu
            for student in students:

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        student[0],
                        student[1],
                        student[2]
                    )
                )

            # Cập nhật số lượng sinh viên
            self.count_label.config(
                text=f"Tổng số sinh viên: {len(students)}"
            )

        except Exception as error:

            messagebox.showerror(
                "Lỗi",
                str(error),
                parent=self.window
            )

        finally:

            if cursor:
                cursor.close()

            if db and db.is_connected():
                db.close()


# Hàm mở cửa sổ
def open_student_renluyen_window(parent):

    StudentRenLuyenWindow(parent)
