import customtkinter as ctk

from components.config import *
from components.content import create_content

opened_menu = None


def create_menu(parent, content_frame, icon, title, submenu_items):

    global opened_menu

    # =====================================================
    # MAIN CONTAINER
    # =====================================================

    container = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )
    container.pack(fill="x", pady=5)

    # =====================================================
    # SUBMENU FRAME
    # =====================================================

    submenu_frame = ctk.CTkFrame(
        container,
        fg_color="transparent"
    )

    # =====================================================
    # TOGGLE MENU
    # =====================================================

    def toggle_menu():

        global opened_menu

        # CLOSE OLD MENU

        if opened_menu and opened_menu != submenu_frame:
            opened_menu.pack_forget()

        # IF CURRENT MENU OPEN -> CLOSE

        if submenu_frame.winfo_ismapped():

            submenu_frame.pack_forget()
            opened_menu = None

            create_content(content_frame, "Admin Dashboard")

        # ELSE OPEN MENU

        else:

            submenu_frame.pack(
                fill="x",
                pady=(5, 0)
            )

            opened_menu = submenu_frame

    # =====================================================
    # MAIN MENU BUTTON
    # =====================================================

    main_btn = ctk.CTkButton(
        container,
        text=f"{icon}   {title}",
        height=50,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=12,
        font=("Segoe UI", 14, "bold"),
        anchor="w",
        command=toggle_menu
    )

    main_btn.pack(fill="x", padx=15)

    # =====================================================
    # SUBMENU BUTTONS
    # =====================================================

    for item in submenu_items:

        sub_btn = ctk.CTkButton(
            submenu_frame,
            text=f"   •  {item}",
            height=38,
            command=lambda item=item: create_content(content_frame, item),
            fg_color="#1e293b",
            hover_color="#334155",
            corner_radius=10,
            font=("Segoe UI", 13),
            anchor="w"
        )

        sub_btn.pack(
            fill="x",
            padx=20,
            pady=3
        )

    return