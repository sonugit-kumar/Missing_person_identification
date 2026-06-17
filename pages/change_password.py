import customtkinter as ctk

from components.config import *


def security_settings_page(content_frame):

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # REMOVE CURSOR ISSUE
    # =====================================================

    content_frame.focus_set()

    title = ctk.CTkLabel(
        content_frame,
        text="Security Settings",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )
    title.pack(anchor="w", padx=40, pady=(30, 5))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Manage system security settings",
        font=("Segoe UI", 18),
        text_color=SUBTEXT
    )
    subtitle.pack(anchor="w", padx=40)

    frame = ctk.CTkFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )
    frame.pack(fill="both", expand=True, padx=40, pady=30)

    fields = [
        "Current Password",
        "New Password",
        "Confirm Password"
    ]

    entries = []

    for field in fields:

        entry = ctk.CTkEntry(
            frame,
            width=500,
            height=50,
            placeholder_text=field,
            show="*",
            corner_radius=12
        )
        entry.pack(pady=15)

        entries.append(entry)

    # =====================================================
    # CLICK OUTSIDE = REMOVE ENTRY CURSOR
    # =====================================================

    def remove_focus(event):
        widget = event.widget

        if not isinstance(widget, ctk.CTkEntry):
            content_frame.focus_set()

    content_frame.bind("<Button-1>", remove_focus)
    frame.bind("<Button-1>", remove_focus)

    security_btn = ctk.CTkButton(
        frame,
        text="Update Security",
        width=200,
        height=40,
        fg_color="#1c9cb9",
        hover_color="#1aaab4",
        font=("Segoe UI", 15, "bold")
    )
    security_btn.pack(pady=30)