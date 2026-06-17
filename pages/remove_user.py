import customtkinter as ctk
from components.config import *


def remove_user_page(content_frame):

    for widget in content_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        content_frame,
        text="Remove User",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(30, 10))

    frame = ctk.CTkFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )

    frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=30
    )

    search_entry = ctk.CTkEntry(
        frame,
        width=400,
        height=50,
        placeholder_text="Enter User ID"
    )

    search_entry.pack(pady=(50, 20))

    remove_btn = ctk.CTkButton(
        frame,
        text="🗑 Remove User",
        width=220,
        height=50,
        fg_color="#dc2626",
        hover_color="#b91c1c"
    )

    remove_btn.pack(pady=20)