# pages/admin_dashboard.py

import customtkinter as ctk

from components.config import *
from components.function import clear_window
from components.menu import create_menu
from components.content import create_content






def open_admin_dashboard():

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
    # LOGO
    # =====================================================

    logo = ctk.CTkLabel(
        sidebar,
        text="👨‍💼 ADMIN PANEL",
        font=("Segoe UI", 30, "bold"),
        text_color="white"
    )
    logo.pack(pady=30)
    
    

    # =====================================================
    # CONTENT FRAME
    # =====================================================

    content_frame = ctk.CTkFrame(
        main_frame,
        fg_color=BG_COLOR
    )
    content_frame.pack(side="right", fill="both", expand=True)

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
    # MISSING PERSON MANAGEMENT
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "🧍",
        "Missing Person Management",
        [
            "Add Missing Person",
            "Update Person Details",
            "Delete Records",
            "View All Records"
        ]
    )

    # =====================================================
    # FACE IDENTIFICATION SYSTEM
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "📷",
        "Face Identification System",
        [
           
            "Start Face Recognition",
            
        ]
    )

    # =====================================================
    # USER MANAGEMENT
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "👥",
        "User Management",
        [
          "Manage Your User"  
        ]
    )
    
    

   
    # =====================================================
    # SYSTEM SETTINGS
    # =====================================================

    create_menu(
        sidebar,
        content_frame,
        "⚙️",
        "System Settings",
        [
            
            "Change Password",
            "Admin Profile"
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

    create_content(content_frame, "Admin Dashboard")