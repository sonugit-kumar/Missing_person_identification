import customtkinter as ctk

from components.config import *
from components.function import clear_window

from pages.admin_login import open_admin_login
from pages.user_login import open_user_login


def open_role_selection():

    clear_window()

    frame = ctk.CTkFrame(
        root,
        fg_color=BG_COLOR
    )
    frame.pack(fill="both", expand=True)

    # ==========================================
    # ANIMATED TITLE
    # ==========================================

    animated_title = ctk.CTkLabel(
        frame,
        text="",
        font=("Segoe UI", 42, "bold"),
        text_color=TEXT
    )
    animated_title.pack(pady=(120, 15))

    full_text = "Missing Person Identifier System"

    def animate_text(index=0):

        if index <= len(full_text):

            animated_title.configure(
                text=full_text[:index]
            )

            root.after(
                70,
                lambda: animate_text(index + 1)
            )

    animate_text()

    # ==========================================
    # SUBTITLE
    # ==========================================

    subtitle = ctk.CTkLabel(
        frame,
        text="AI Based Face Identification Platform",
        font=("Segoe UI", 20),
        text_color=SUBTEXT
    )
    subtitle.pack(pady=(0, 70))

    # ==========================================
    # BUTTON FRAME
    # ==========================================

    button_frame = ctk.CTkFrame(
        frame,
        fg_color=BG_COLOR
    )
    button_frame.pack()

    # ==========================================
    # ADMIN BUTTON
    # ==========================================

    admin_btn = ctk.CTkButton(
        button_frame,
        text="👨‍💼 Admin",
        width=280,
        height=130,
        corner_radius=25,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        font=("Segoe UI", 28, "bold"),
        command=open_admin_login
    )
    admin_btn.pack(side="left", padx=40)

    # ==========================================
    # USER BUTTON
    # ==========================================

    user_btn = ctk.CTkButton(
        button_frame,
        text="👤 User",
        width=280,
        height=130,
        corner_radius=25,
        fg_color=CARD_COLOR,
        hover_color="#334155",
        font=("Segoe UI", 28, "bold"),
        command=open_user_login
    )
    user_btn.pack(side="left", padx=40)