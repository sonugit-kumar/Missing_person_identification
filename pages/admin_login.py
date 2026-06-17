# pages/admin_login.py

import customtkinter as ctk

from components.config import *
from components.function import clear_window


def open_admin_login():

    clear_window()

    # =====================================================
    # MAIN LOGIN FRAME
    # =====================================================

    frame = ctk.CTkFrame(
        root,
        width=430,
        height=540,
        fg_color=CARD_COLOR,
        corner_radius=22,
        border_width=2,
        border_color="#2563eb"
    )

    frame.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    frame.pack_propagate(False)

    # =====================================================
    # ICON
    # =====================================================

    icon_label = ctk.CTkLabel(
        frame,
        text="👨‍💼",
        font=("Segoe UI Emoji", 55)
    )

    icon_label.pack(pady=(25, 5))

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        frame,
        text="Admin Login",
        font=("Segoe UI", 28, "bold"),
        text_color="white"
    )

    title.pack()

    subtitle = ctk.CTkLabel(
        frame,
        text="Missing Person Identification System",
        font=("Segoe UI", 13),
        text_color=SUBTEXT
    )

    subtitle.pack(pady=(3, 25))

    # =====================================================
    # USERNAME ENTRY
    # =====================================================

    username_entry = ctk.CTkEntry(
        frame,
        width=300,
        height=50,
        placeholder_text="Enter Admin Username",
        corner_radius=12,
        font=("Segoe UI", 14)
    )

    username_entry.pack(pady=10)

    # =====================================================
    # PASSWORD ENTRY
    # =====================================================

    password_entry = ctk.CTkEntry(
        frame,
        width=300,
        height=50,
        placeholder_text="Enter Password",
        show="*",
        corner_radius=12,
        font=("Segoe UI", 14)
    )

    password_entry.pack(pady=10)

    # =====================================================
    # REMOVE ENTRY FOCUS
    # =====================================================

    def remove_entry_focus(event):

        clicked_widget = event.widget

        if clicked_widget not in [username_entry, password_entry]:
            frame.focus_set()

    frame.bind("<Button-1>", remove_entry_focus)

    # =====================================================
    # ERROR LABEL
    # =====================================================

    error_label = ctk.CTkLabel(
        frame,
        text="",
        text_color="red",
        font=("Segoe UI", 12)
    )

    error_label.pack()

    # =====================================================
    # LOGIN FUNCTION
    # =====================================================

    def login_admin():

        admin_username = "admin"
        admin_password = "1234"

        entered_username = username_entry.get()
        entered_password = password_entry.get()

        # ================= VALID LOGIN ================= #

        if (
            entered_username == admin_username
            and entered_password == admin_password
        ):

            from pages.admin_dashboard import open_admin_dashboard

            open_admin_dashboard()

        # ================= INVALID LOGIN ================= #

        else:

            error_label.configure(
                text="Invalid Username or Password"
            )

    # =====================================================
    # LOGIN BUTTON
    # =====================================================

    login_btn = ctk.CTkButton(
        frame,
        text="Login",
        width=300,
        height=45,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        corner_radius=12,
        font=("Segoe UI", 14, "bold"),
        command=login_admin
    )

    login_btn.pack(pady=(20, 10))

    # =====================================================
    # FORGOT PASSWORD FUNCTION
    # =====================================================

    def open_forgot_password():

        # CLEAR FRAME

        for widget in frame.winfo_children():
            widget.destroy()

        # ================= TITLE ================= #

        forgot_title = ctk.CTkLabel(
            frame,
            text="Forgot Password",
            font=("Segoe UI", 28, "bold")
        )

        forgot_title.pack(pady=(40, 10))

        forgot_subtitle = ctk.CTkLabel(
            frame,
            text="Enter your email address",
            font=("Segoe UI", 13),
            text_color=SUBTEXT
        )

        forgot_subtitle.pack(pady=(0, 25))

        # ================= EMAIL ENTRY ================= #

        email_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=50,
            placeholder_text="Enter Email Address",
            corner_radius=12,
            font=("Segoe UI", 14)
        )

        email_entry.pack(pady=15)

        # ================= SEND BUTTON ================= #

        send_btn = ctk.CTkButton(
            frame,
            text="Send Reset Link",
            width=300,
            height=45,
            fg_color=BLUE,
            hover_color=BLUE_HOVER,
            corner_radius=12,
            font=("Segoe UI", 14, "bold")
        )

        send_btn.pack(pady=20)

        # ================= BACK TO LOGIN ================= #

        back_login_btn = ctk.CTkButton(
            frame,
            text="⬅ Back to Login",
            width=300,
            height=42,
            fg_color="#334155",
            hover_color="#475569",
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            command=open_admin_login
        )

        back_login_btn.pack(pady=10)

    # =====================================================
    # FORGOT PASSWORD BUTTON
    # =====================================================

    forgot_btn = ctk.CTkButton(
        frame,
        text="Forgot Password?",
        width=170,
        height=28,
        fg_color="transparent",
        hover_color="#1e293b",
        text_color="#60a5fa",
        font=("Segoe UI", 12),
        command=open_forgot_password
    )

    forgot_btn.pack()

    # =====================================================
    # BACK FUNCTION
    # =====================================================

    def back_to_role():

        from pages.role_selection import open_role_selection

        open_role_selection()

    # =====================================================
    # BACK BUTTON
    # =====================================================

    back_btn = ctk.CTkButton(
        frame,
        text="⬅ Back",
        width=300,
        height=42,
        fg_color="#334155",
        hover_color="#475569",
        corner_radius=12,
        font=("Segoe UI", 14, "bold"),
        command=back_to_role
    )

    back_btn.pack(pady=(15, 15))