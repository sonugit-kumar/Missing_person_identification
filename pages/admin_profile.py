
import customtkinter as ctk

from components.config import *


def admin_profile_page(content_frame):

    # =====================================================
    # CLEAR OLD WIDGETS
    # =====================================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # REMOVE CURSOR FOCUS FUNCTION
    # =====================================================

    entry_widgets = []

    def remove_focus(event):

        clicked_widget = event.widget

        if clicked_widget not in entry_widgets:
            content_frame.focus_set()

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        content_frame,
        text="Admin Profile",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(30, 5))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Manage administrator profile information",
        font=("Segoe UI", 18),
        text_color=SUBTEXT
    )

    subtitle.pack(anchor="w", padx=40)

    # =====================================================
    # MAIN PROFILE FRAME
    # =====================================================

    profile_frame = ctk.CTkFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )

    profile_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=30
    )

    # =====================================================
    # PROFILE ICON
    # =====================================================

    icon_label = ctk.CTkLabel(
        profile_frame,
        text="👨‍💼",
        font=("Segoe UI Emoji", 80)
    )

    icon_label.pack(pady=(30, 20))

    # =====================================================
    # FORM FRAME
    # =====================================================

    form_frame = ctk.CTkFrame(
        profile_frame,
        fg_color="transparent"
    )

    form_frame.pack()

    # =====================================================
    # ENTRY FIELDS
    # =====================================================

    fields = [
        "Admin Name",
        "Email Address",
        "Phone Number",
        "Role"
    ]

    for field in fields:

        entry = ctk.CTkEntry(
            form_frame,
            width=500,
            height=50,
            placeholder_text=field,
            corner_radius=12,
            font=("Segoe UI", 15)
        )

        entry.pack(pady=10)

        entry_widgets.append(entry)

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    btn_frame = ctk.CTkFrame(
        profile_frame,
        fg_color="transparent"
    )

    btn_frame.pack(pady=30)

    # =====================================================
    # UPDATE PROFILE BUTTON
    # =====================================================

    update_btn = ctk.CTkButton(
        btn_frame,
        text="Update Profile",
        width=200,
        height=55,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=12,
        font=("Segoe UI", 15, "bold")
    )

    update_btn.pack(side="left", padx=15)

    # =====================================================
    # RESET BUTTON
    # =====================================================

    reset_btn = ctk.CTkButton(
        btn_frame,
        text="Reset",
        width=200,
        height=55,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        corner_radius=12,
        font=("Segoe UI", 15, "bold")
    )

    reset_btn.pack(side="left", padx=15)

    # =====================================================
    # REMOVE CURSOR STUCK ISSUE
    # =====================================================

    content_frame.bind("<Button-1>", remove_focus)
    profile_frame.bind("<Button-1>", remove_focus)
    form_frame.bind("<Button-1>", remove_focus)