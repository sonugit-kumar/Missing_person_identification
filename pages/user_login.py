# pages/user_login.py

import customtkinter as ctk

from components.config import *
from components.function import clear_window


def open_user_login():

    clear_window()

    # =====================================================
    # MAIN FRAME
    # =====================================================

    frame = ctk.CTkFrame(
        root,
        width=430,
        height=600,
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
    # REMOVE CURSOR FOCUS FUNCTION
    # =====================================================

    def remove_focus(event):

        clicked_widget = event.widget

        allowed_widgets = [
            email_entry,
            password_entry,
            name_entry,
            register_email_entry,
            register_password_entry,
            confirm_password_entry
        ]

        if clicked_widget not in allowed_widgets:
            root.focus()

    # =====================================================
    # DEFAULT EMPTY VARIABLES
    # =====================================================

    email_entry = None
    password_entry = None
    name_entry = None
    register_email_entry = None
    register_password_entry = None
    confirm_password_entry = None

    # =====================================================
    # LOGIN PAGE FUNCTION
    # =====================================================

    def show_login_page():

        nonlocal email_entry
        nonlocal password_entry

        # CLEAR FRAME

        for widget in frame.winfo_children():
            widget.destroy()

        # ================= ICON ================= #

        icon_label = ctk.CTkLabel(
            frame,
            text="👤",
            font=("Segoe UI Emoji", 55)
        )

        icon_label.pack(pady=(25, 5))

        # ================= TITLE ================= #

        title = ctk.CTkLabel(
            frame,
            text="User Login",
            font=("Segoe UI", 28, "bold")
        )

        title.pack()

        subtitle = ctk.CTkLabel(
            frame,
            text="Missing Person Identification System",
            font=("Segoe UI", 13),
            text_color=SUBTEXT
        )

        subtitle.pack(pady=(3, 25))

        # ================= EMAIL ENTRY ================= #

        email_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=50,
            placeholder_text="Enter Email Address",
            corner_radius=12
        )

        email_entry.pack(pady=10)

        # ================= PASSWORD ENTRY ================= #

        password_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=50,
            placeholder_text="Enter Password",
            show="*",
            corner_radius=12
        )

        password_entry.pack(pady=10)

        # ================= ERROR LABEL ================= #

        error_label = ctk.CTkLabel(
            frame,
            text="",
            text_color="red",
            font=("Segoe UI", 12)
        )

        error_label.pack()

        # ================= LOGIN FUNCTION ================= #

        def login_user():

            correct_email = "user@gmail.com"
            correct_password = "1234"

            entered_email = email_entry.get()
            entered_password = password_entry.get()

            # VALID LOGIN

            if (
                entered_email == correct_email
                and entered_password == correct_password
            ):

                from pages.user_dashboard import open_user_dashboard

                open_user_dashboard()

            # INVALID LOGIN

            else:

                error_label.configure(
                    text="Invalid Email or Password"
                )

        # ================= LOGIN BUTTON ================= #

        login_btn = ctk.CTkButton(
            frame,
            text="Login",
            width=300,
            height=45,
            fg_color=BLUE,
            hover_color=BLUE_HOVER,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            command=login_user
        )

        login_btn.pack(pady=(20, 10))

        # ================= REGISTER LINK ================= #

        register_btn = ctk.CTkButton(
            frame,
            text="New User? Register Here",
            width=200,
            height=28,
            fg_color="transparent",
            hover_color="#1e293b",
            text_color="#60a5fa",
            font=("Segoe UI", 12),
            command=show_register_page
        )

        register_btn.pack()

        # ================= BACK BUTTON ================= #

        def back_to_role():

            from pages.role_selection import open_role_selection

            open_role_selection()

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

        # ================= REMOVE FOCUS ================= #

        frame.bind("<Button-1>", remove_focus)

    # =====================================================
    # REGISTER PAGE FUNCTION
    # =====================================================

    def show_register_page():

        nonlocal name_entry
        nonlocal register_email_entry
        nonlocal register_password_entry
        nonlocal confirm_password_entry

        # CLEAR FRAME

        for widget in frame.winfo_children():
            widget.destroy()

        # ================= TITLE ================= #

        title = ctk.CTkLabel(
            frame,
            text="User Registration",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(pady=(30, 10))

        subtitle = ctk.CTkLabel(
            frame,
            text="Create New Account",
            font=("Segoe UI", 13),
            text_color=SUBTEXT
        )

        subtitle.pack(pady=(0, 20))

        # ================= NAME ENTRY ================= #

        name_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=48,
            placeholder_text="Enter Full Name",
            corner_radius=12
        )

        name_entry.pack(pady=10)

        # ================= EMAIL ENTRY ================= #

        register_email_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=48,
            placeholder_text="Enter Email",
            corner_radius=12
        )

        register_email_entry.pack(pady=10)

        # ================= PASSWORD ENTRY ================= #

        register_password_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=48,
            placeholder_text="Create Password",
            show="*",
            corner_radius=12
        )

        register_password_entry.pack(pady=10)

        # ================= CONFIRM PASSWORD ================= #

        confirm_password_entry = ctk.CTkEntry(
            frame,
            width=300,
            height=48,
            placeholder_text="Confirm Password",
            show="*",
            corner_radius=12
        )

        confirm_password_entry.pack(pady=10)

        # ================= ERROR LABEL ================= #

        register_error = ctk.CTkLabel(
            frame,
            text="",
            text_color="red",
            font=("Segoe UI", 12)
        )

        register_error.pack()

        # ================= REGISTER FUNCTION ================= #

        def register_user():

            password = register_password_entry.get()
            confirm_password = confirm_password_entry.get()

            if (
                name_entry.get() == ""
                or register_email_entry.get() == ""
                or password == ""
                or confirm_password == ""
            ):

                register_error.configure(
                    text="All Fields Are Required"
                )

            elif password != confirm_password:

                register_error.configure(
                    text="Passwords Do Not Match"
                )

            elif len(password) < 4:

                register_error.configure(
                    text="Password Must Be At Least 4 Characters"
                )

            else:

                register_error.configure(
                    text="Registration Successful ✅",
                    text_color="green"
                )

        # ================= REGISTER BUTTON ================= #

        register_btn = ctk.CTkButton(
            frame,
            text="Register",
            width=300,
            height=45,
            fg_color=BLUE,
            hover_color=BLUE_HOVER,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            command=register_user
        )

        register_btn.pack(pady=(25, 10))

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
            command=show_login_page
        )

        back_login_btn.pack(pady=10)

        # ================= REMOVE FOCUS ================= #

        frame.bind("<Button-1>", remove_focus)

    # =====================================================
    # OPEN LOGIN PAGE FIRST
    # =====================================================

    show_login_page()