import tkinter as tk
from tkinter import ttk

BG = "#F3F6FA"
WHITE = "#FFFFFF"
NAVY = "#172B4D"
MUTED = "#64748B"
BLUE = "#2563EB"
BLUE_DARK = "#1D4ED8"
BORDER = "#E2E8F0"


def configure_style(root):
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure(
        "App.Treeview",
        background=WHITE,
        foreground=NAVY,
        fieldbackground=WHITE,
        rowheight=30,
        font=("Segoe UI", 10),
        borderwidth=0
    )
    style.configure(
        "App.Treeview.Heading",
        background="#EAF0F8",
        foreground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padding=(8, 10)
    )
    style.map(
        "App.Treeview",
        background=[("selected", "#DBEAFE")],
        foreground=[("selected", NAVY)]
    )


def page_header(parent, title, subtitle, back_command):
    top = tk.Frame(parent, bg=BG)
    top.pack(fill="x", padx=34, pady=(24, 12))

    tk.Button(
        top, text="←  Quay lại", command=back_command,
        bg=WHITE, fg=NAVY, activebackground="#EAF0F8",
        activeforeground=NAVY, relief="flat", bd=0,
        font=("Segoe UI", 10, "bold"), padx=14, pady=9,
        cursor="hand2"
    ).pack(anchor="w", pady=(0, 18))

    tk.Label(
        top, text=title, bg=BG, fg=NAVY,
        font=("Segoe UI", 23, "bold")
    ).pack(anchor="w")

    tk.Label(
        top, text=subtitle, bg=BG, fg=MUTED,
        font=("Segoe UI", 10)
    ).pack(anchor="w", pady=(5, 0))
    return top


def section_card(parent, title, description=None):
    card = tk.Frame(parent, bg=WHITE, highlightthickness=1, highlightbackground=BORDER)
    tk.Label(
        card, text=title, bg=WHITE, fg=NAVY,
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w", padx=18, pady=(16, 4))
    if description:
        tk.Label(
            card, text=description, bg=WHITE, fg=MUTED,
            font=("Segoe UI", 9), wraplength=650, justify="left"
        ).pack(anchor="w", padx=18, pady=(0, 12))
    return card


def action_button(parent, title, description, command, accent=False):
    bg = BLUE if accent else WHITE
    fg = WHITE if accent else NAVY
    active_bg = BLUE_DARK if accent else "#F1F5F9"
    button = tk.Frame(parent, bg=bg, highlightthickness=1,
                      highlightbackground=BLUE if accent else BORDER)
    button.pack_propagate(False)

    content = tk.Frame(button, bg=bg)
    content.pack(fill="both", expand=True, padx=16, pady=12)

    tk.Label(
        content, text=title, bg=bg, fg=fg,
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w")
    tk.Label(
        content, text=description, bg=bg,
        fg="#DBEAFE" if accent else MUTED,
        font=("Segoe UI", 9), wraplength=280, justify="left"
    ).pack(anchor="w", pady=(5, 0))

    def bind_click(widget):
        widget.bind("<Button-1>", lambda event: command())
        widget.configure(cursor="hand2")

    for widget in (button, content, *content.winfo_children()):
        bind_click(widget)

    def on_enter(event):
        button.configure(bg=active_bg)
        content.configure(bg=active_bg)
        for child in content.winfo_children():
            child.configure(bg=active_bg)

    def on_leave(event):
        button.configure(bg=bg)
        content.configure(bg=bg)
        for child in content.winfo_children():
            child.configure(bg=bg)

    for widget in (button, content, *content.winfo_children()):
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    return button
