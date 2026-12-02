
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_server_connection


class ListStudentWindow:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Danh sách sinh viên")
        self.window.geometry("1000x550")
        self.window.resizable(True, True)

        self.create_widgets()
        self.load_students()

    def create_widgets(self):

        # Tiêu đề
        title = tk.Label(
            self.window,
            text="DANH SÁCH SINH VIÊN",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=15)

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
            "Ngaysinh",
            "Gioitinh",
            "Khoa"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Tiêu đề cột
        self.tree.heading("MSSV", text="MSSV")
        self.tree.heading("HoVaTen", text="Họ và tên")
        self.tree.heading("Ngaysinh", text="Ngày sinh")
        self.tree.heading("Gioitinh", text="Giới tính")
        self.tree.heading("Khoa", text="Khoa")

        # Độ rộng cột
        self.tree.column("MSSV", width=120, anchor="center")
        self.tree.column("HoVaTen", width=250, anchor="w")
        self.tree.column("Ngaysinh", width=150, anchor="center")
        self.tree.column("Gioitinh", width=120, anchor="center")
        self.tree.column("Khoa", width=200, anchor="center")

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

        # Số lượng sinh viên
        self.count_label = tk.Label(
            self.window,
            text="Tổng số sinh viên: 0",
            font=("Arial", 11)
        )
        self.count_label.pack(pady=5)

        # Nút làm mới
        refresh_button = tk.Button(
            self.window,
            text="LÀM MỚI",
            width=15,
            command=self.load_students
        )
        refresh_button.pack(pady=10)

    def load_students(self):

        db = None
        cursor = None

        try:
            db = get_server_connection()
            cursor = db.cursor()

            # Chọn database
            cursor.execute("USE student_management")

            # Truy vấn toàn bộ sinh viên
            cursor.execute("""
                SELECT MSSV, HoVaTen, Ngaysinh, Gioitinh, Khoa
                FROM SINH_VIEN
                ORDER BY MSSV
            """)

            students = cursor.fetchall()

            # Xóa dữ liệu cũ
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Đưa dữ liệu vào bảng
            for student in students:

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        student[0],
                        student[1],
                        str(student[2]) if student[2] else "",
                        student[3],
                        student[4]
                    )
                )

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


# Hàm mở cửa sổ danh sách sinh viên
def open_list_student_window(parent):

    ListStudentWindow(parent)
