import tkinter as tk

from screens.menu import Menu
from screens.student_management import StudentManagement
from screens.general_info import GeneralInfo
from screens.functions import Functions


class Application:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Student Management System")
        self.root.geometry("1000x680")
        self.root.minsize(900, 620)
        self.root.configure(bg="#F3F6FA")

        self.screens = {}
        self.register_screens()
        self.show_screen("MENU")

        self.root.bind("<Escape>", lambda event: self.show_screen("MENU"))

    def register_screens(self):
        self.screens["MENU"] = Menu(self.root, self.show_screen)
        self.screens["STUDENT_MANAGEMENT"] = StudentManagement(self.root, self.show_screen)
        self.screens["GENERAL_INFO"] = GeneralInfo(self.root, self.show_screen)
        self.screens["FUNCTIONS"] = Functions(self.root, self.show_screen)

        for screen in self.screens.values():
            screen.place(x=0, y=0, relwidth=1, relheight=1)

    def show_screen(self, screen_name):
        screen = self.screens.get(screen_name)
        if screen is not None:
            screen.tkraise()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    Application().run()
