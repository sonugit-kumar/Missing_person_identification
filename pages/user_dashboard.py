import customtkinter as ctk

from components.config import *
from components.function import clear_window
from components.menu import create_menu
from components.content import create_content


def open_user_dashboard():

    clear_window()

    # =====================================================
    # MAIN FRAME
    # =====================================================

    main_frame = ctk.CTkFrame(
        root,
        fg_color=BG_COLOR
    )
    main_frame.pack(fill="both", expand=True)

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = ctk.CTkScrollableFrame(
        main_frame,
        width=320,
        fg_color=SIDEBAR_COLOR
    )
    sidebar.pack(side="left", fill="y")

    # =====================================================
    # CONTENT FRAME
    # =====================================================

    content_frame = ctk.CTkFrame(
        main_frame,
        fg_color=BG_COLOR
    )
    content_frame.pack(side="right", fill="both", expand=True)

    # =====================================================
    # LOGO
    # =====================================================

    logo = ctk.CTkLabel(
        sidebar,
        text="👤 USER PANEL",
        font=("Segoe UI", 28, "bold"),
        text_color="white"
    )
    logo.pack(pady=30)

    # =====================================================
    # DASHBOARD MENU
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "🏠",
        "Dashboard",
        [
            "Home",
            "Notifications"
        ]
    )

    # =====================================================
    # REPORT MISSING PERSON
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "📝",
        "Report Missing Person",
        [
            "Add Missing Person",
            "Request Information Update",
            
        ]
    )

    # =====================================================
    # SEARCH SYSTEM
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "🔍",
        "Search System",
        [
            "View All Records"
            
        ]
    )


    # =====================================================
    # PROFILE MENU
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "👤",
        "Profile",
        [
            "My Profile",
            "Change Password" ## change password
        ]
    )

    # =====================================================
    # HELP & SUPPORT
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "⚙️",
        "Help & Support",
        [
            
            "Contact Admin"
        ]
    )

    # =====================================================
    # LOGOUT BUTTON
    # =====================================================
    
    def logout():
        from pages.role_selection import open_role_selection
        open_role_selection()

    

    logout_btn = ctk.CTkButton(
        sidebar,
        text="🚪 Logout",
        height=45,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        font=("Segoe UI", 15, "bold"),
        command=logout
    )
    logout_btn.pack(fill="x", padx=15, pady=20)

    # =====================================================
    # DEFAULT CONTENT
    # =====================================================

    create_content(content_frame, "User Dashboard")