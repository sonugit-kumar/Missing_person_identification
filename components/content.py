# import customtkinter as ctk
# import cv2

# from PIL import Image, ImageTk

# from components.config import *
# from pages.delete_record import delete_records_page
# from pages.add_missing_person import add_missing_person_page
# from pages.update_missing_person_detail import update_missing_person
# from pages.view_all_record import view_all_record
# from pages.start_face_recognition import start_face_recognition
# from pages.notification import notifications_page
# from pages.user_management import open_user_management
# from pages.admin_profile import admin_profile_page
# from pages.change_password import  security_settings_page
# from pages.request_information_update import request_information_update_page
# from pages.user_profile import user_profile_page
# from pages.contact_admin import contact_admin_page
# import pyodbc


 



# # =========================================================
# # CREATE CONTENT
# # =========================================================

# def create_content(content_frame, title_text):

#     # =====================================================
#     # CLEAR OLD CONTENT
#     # =====================================================

#     for widget in content_frame.winfo_children():
#         widget.destroy()

#     # =====================================================
#     # HOME PAGE
#     # =====================================================

#     if title_text == "Home" or title_text == "Admin Dashboard" or title_text == "User Dashboard":

#         title = ctk.CTkLabel(
#         content_frame,
#         text=title_text,
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#         )
#         title.pack(anchor="w", padx=40, pady=(40, 10))

#         subtitle = ctk.CTkLabel(
#             content_frame,
#             text="Missing Person Identification System",
#             font=("Segoe UI", 18),
#             text_color=SUBTEXT
#         )
#         subtitle.pack(anchor="w", padx=40)

#         # =================================================
#         # CARDS FRAME
#         # =================================================

#         cards_frame = ctk.CTkFrame(
#             content_frame,
#             fg_color=BG_COLOR
#         )
#         cards_frame.pack(fill="both", padx=30, pady=40)

#         for i in range(3):
#            cards_frame.grid_columnconfigure(i, weight=1)
#         cards = [

#             ("👥", "Total Cases", "245"),
#             ("📍", "Active Searches", "89"),
#             ("📄", "Reports", "120"),
#             ("✅", "Found Persons", "160"),
#             ("👤", "Total Users", "75"),
#             ("⚠️", "Pending Complaints", "12")

#         ]

#         for index, (icon, text, value) in enumerate(cards):

#             row = index // 3
#             col = index % 3
#             card = ctk.CTkFrame(
#                 cards_frame,
#                 fg_color=CARD_COLOR,
#                 corner_radius=20,
#                 width=260,
#                 height=180,
#                 border_width=1,
#                 border_color="white"
#             )

#             card.grid(
#                 row=row,
#                 column=col,
#                 padx=15,
#                 pady=15,
#                 sticky="nsew"
#             )

#             card.grid_propagate(False)

#             center_frame = ctk.CTkFrame(
#                 card,
#                 fg_color="transparent"
#             )

#             center_frame.place(
#                 relx=0.5,
#                 rely=0.5,
#                 anchor="center"
#             )

#             icon_label = ctk.CTkLabel(
#                 center_frame,
#                 text=icon,
#                 font=("Segoe UI Emoji", 42)
#             )
#             icon_label.pack(pady=(0, 10))

#             label = ctk.CTkLabel(
#                 center_frame,
#                 text=text,
#                 font=("Segoe UI", 18, "bold")
#             )
#             label.pack()

#             value_label = ctk.CTkLabel(
#                 center_frame,
#                 text=value,
#                 font=("Segoe UI", 28, "bold"),
#                 text_color="#3b82f6"
#             )
#             value_label.pack(pady=(10, 0))

#         return
   
        
    
        
        
        
        
#     if title_text == "Notifications":
#         notifications_page(content_frame)
#         return
    
    


    
        
   
#     # =====================================================
#     # UPDATE PERSON FUNCTION CALL
#     # =====================================================
    
    
    
#     # =====================================================
#     # CONTACT ADMIN CALLING
#     # =====================================================
    
#     if title_text == "Contact Admin":
#         contact_admin_page(content_frame)
#         return



#     if title_text == "Update Person Details":
#         update_missing_person(content_frame)
#         return

    
#     # =====================================================
#     # VIEW ALL RECORDS PAGE
#     # =====================================================

#     if title_text == "View All Records":
#         view_all_record(content_frame)
#         return 
    
    
#     # =====================================================
#     # ADD MISSING PERSON FUNCTION CALLING
#     # =====================================================
        
#     if title_text == "Add Missing Person":

#         add_missing_person_page(content_frame)

#         return
    
#     if title_text == "Manage Your Users":
#         open_user_management(content_frame)
#         return
    
    
#     if title_text == "Manage Your User":
#        open_user_management(content_frame)
#        return
    
    
#     if title_text == "Change Password":
#        security_settings_page(content_frame)
#        return
   
#     if title_text == "My Profile":
#         user_profile_page(content_frame)
#         return
    
#     if title_text == "Request Information Update":
#         request_information_update_page(content_frame)
#         return
    
#     if title_text == "Admin Profile":
#         admin_profile_page(content_frame)
#         return
        
    
    
    
    
#         # =====================================================
#         # DELETE RECORDS PAGE FUNCTION CALLING
#         # =====================================================
        
    
        
        
        
#     elif title_text == "Delete Records":

#       delete_records_page(content_frame)
#       return
  
#         # =====================================================
#         # LIVE CAMERA DETECTION
#         # =====================================================

#     if title_text == "Start Face Recognition":
#       start_face_recognition(content_frame)
#       return


        
    
import customtkinter as ctk
import cv2

from PIL import Image, ImageTk

from components.config import *
from pages.delete_record import delete_records_page
from pages.add_missing_person import add_missing_person_page
from pages.update_missing_person_detail import update_missing_person
from pages.view_all_record import view_all_record
from pages.start_face_recognition import start_face_recognition
from pages.notification import notifications_page
from pages.user_management import open_user_management
from pages.admin_profile import admin_profile_page
from pages.change_password import security_settings_page
from pages.request_information_update import request_information_update_page
from pages.user_profile import user_profile_page
from pages.contact_admin import contact_admin_page

import pyodbc


# =========================================================
# CREATE CONTENT
# =========================================================

def create_content(content_frame, title_text):

    # =====================================================
    # CLEAR OLD CONTENT
    # =====================================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # HOME PAGE
    # =====================================================

    if title_text == "Home" or title_text == "Admin Dashboard" or title_text == "User Dashboard":
        
        # =================================================
        # TOP RIGHT DATE TIME + NOTIFICATION BAR
        # =================================================

        from datetime import datetime

        top_bar = ctk.CTkFrame(
            content_frame,
            fg_color="#1e293b",
            corner_radius=10,
            border_width=1,
            border_color="#334155",
            height=55
        )

        top_bar.pack(
        anchor="ne",
        padx=30,
        pady=(10, 0)
        )

        top_bar.pack_propagate(False)

        # =============================================
        # RIGHT FRAME
        # =============================================

        right_frame = ctk.CTkFrame(
            top_bar,
            fg_color="transparent"
        )

        right_frame.pack(
            side="right",
            padx=15,
            pady=10
        )

        # =============================================
        # NOTIFICATION COUNT
        # =============================================

        try:

            conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=SONU\MSSQLSERVER01;'
                r'DATABASE=MissingPersonDB;'
                r'Trusted_Connection=yes;'
            )

            cursor = conn.cursor()

            cursor.execute("""
            SELECT COUNT(*)
            FROM notifications
            """)

            notification_count = cursor.fetchone()[0]

            conn.close()

        except:

            notification_count = 0

        # =============================================
        # NOTIFICATION LABEL
        # =============================================

        notification_label = ctk.CTkLabel(
            right_frame,
            text=f"🔔 {notification_count}",
            font=("Segoe UI", 16, "bold"),
            text_color="#fa1530"
        )

        notification_label.pack(
            side="right",
            padx=(19, 0)
        )

        # =============================================
        # DATE TIME LABEL
        # =============================================

        time_label = ctk.CTkLabel(
            right_frame,
            text="",
            font=("Segoe UI", 16, "bold"),
            text_color="#38bdf8"
        )

        time_label.pack(
            side="right"
        )

        # =============================================
        # LIVE TIME FUNCTION
        # =============================================

        def update_time():

            current_time = datetime.now().strftime(
                "%d-%m-%Y  %I:%M:%S %p"
            )

            time_label.configure(
                text=f"📅 {current_time}"
            )

            content_frame.after(
                1000,
                update_time
            )

        update_time() 

        title = ctk.CTkLabel(
            content_frame,
            text=title_text,
            font=("Segoe UI", 34, "bold"),
            text_color=TEXT
        )
        title.pack(anchor="w", padx=40, pady=(40, 10))

        subtitle = ctk.CTkLabel(
            content_frame,
            text="Missing Person Identification System",
            font=("Segoe UI", 18),
            text_color=SUBTEXT
        )
        subtitle.pack(anchor="w", padx=40)

        # =================================================
        # DATABASE CONNECTION
        # =================================================

        try:

            conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=SONU\MSSQLSERVER01;'
                r'DATABASE=MissingPersonDB;'
                r'Trusted_Connection=yes;'
            )

            cursor = conn.cursor()

            # =============================================
            # TOTAL CASES
            # =============================================

            cursor.execute(
                "SELECT COUNT(*) FROM missing_persons"
            )

            total_cases = cursor.fetchone()[0]

            # =============================================
            # ACTIVE SEARCHES
            # =============================================

            cursor.execute("""
                SELECT COUNT(*)
                FROM missing_persons
                WHERE status='Searching'
            """)

            active_searches = cursor.fetchone()[0]

            # =============================================
            # REPORTS
            # =============================================

            cursor.execute(
                "SELECT COUNT(*) FROM notifications"
            )

            reports = cursor.fetchone()[0]

            # =============================================
            # FOUND PERSONS
            # =============================================

            cursor.execute("""
                SELECT COUNT(*)
                FROM missing_persons
                WHERE status='Found'
            """)

            found_persons = cursor.fetchone()[0]

            # =============================================
            # USERS
            # =============================================

            try:

                cursor.execute(
                    "SELECT COUNT(*) FROM users"
                )

                total_users = cursor.fetchone()[0]

            except:

                total_users = 0

            # =============================================
            # PENDING
            # =============================================

            cursor.execute("""
                SELECT COUNT(*)
                FROM missing_persons
                WHERE status='Pending'
            """)

            pending_complaints = cursor.fetchone()[0]

            # conn.close()

        except Exception as e:

            print("Dashboard Error:", e)

            total_cases = 0
            active_searches = 0
            reports = 0
            found_persons = 0
            total_users = 0
            pending_complaints = 0

        # =================================================
        # CARDS FRAME
        # =================================================

        cards_frame = ctk.CTkFrame(
            content_frame,
            fg_color=BG_COLOR
        )

        cards_frame.pack(
            fill="both",
            padx=30,
            pady=40
        )

        for i in range(3):

            cards_frame.grid_columnconfigure(
                i,
                weight=1
            )
            
        cursor.execute("""
        SELECT COUNT(*)
        FROM update_requests
        """)

        pending_updates = cursor.fetchone()[0]

        # =================================================
        # DYNAMIC CARDS
        # =================================================

        cards = [

            ("👥", "Total Cases", total_cases, "#3b82f6"),

            ("📍", "Active Searches", active_searches, "#f59e0b"),

            ("📄", "Reports", reports, "#8b5cf6"),

            ("✅", "Found Persons", found_persons, "#22c55e"),

            ("👤", "Total Users", total_users, "#06b6d4"),

            ("⚠️", "Pending Updates", pending_updates, "#ef4444")

        ]

        # =================================================
        # CREATE CARDS
        # =================================================

        for index, (icon, text, value, color) in enumerate(cards):

            row = index // 3
            col = index % 3

            card = ctk.CTkFrame(
                cards_frame,
                fg_color=CARD_COLOR,
                corner_radius=20,
                width=260,
                height=180,
                border_width=1,
                border_color="white"
            )

            card.grid(
                row=row,
                column=col,
                padx=15,
                pady=15,
                sticky="nsew"
            )

            card.grid_propagate(False)

            center_frame = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            center_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )

            # =============================================
            # ICON
            # =============================================

            icon_label = ctk.CTkLabel(
                center_frame,
                text=icon,
                font=("Segoe UI Emoji", 42)
            )

            icon_label.pack(
                pady=(0, 10)
            )

            # =============================================
            # TITLE
            # =============================================

            label = ctk.CTkLabel(
                center_frame,
                text=text,
                font=("Segoe UI", 18, "bold")
            )

            label.pack()

            # =============================================
            # VALUE
            # =============================================

            value_label = ctk.CTkLabel(
                center_frame,
                text=str(value),
                font=("Segoe UI", 28, "bold"),
                text_color=color
            )

            value_label.pack(
                pady=(10, 0)
            )

        return

    # =====================================================
    # NOTIFICATIONS
    # =====================================================

    if title_text == "Notifications":
        notifications_page(content_frame)
        return

    # =====================================================
    # CONTACT ADMIN
    # =====================================================

    if title_text == "Contact Admin":
        contact_admin_page(content_frame)
        return

    # =====================================================
    # UPDATE PERSON
    # =====================================================

    if title_text == "Update Person Details":
        update_missing_person(content_frame)
        return

    # =====================================================
    # VIEW ALL RECORDS
    # =====================================================

    if title_text == "View All Records":
        view_all_record(content_frame)
        return

    # =====================================================
    # ADD MISSING PERSON
    # =====================================================

    if title_text == "Add Missing Person":

        add_missing_person_page(content_frame)

        return

    # =====================================================
    # USER MANAGEMENT
    # =====================================================

    if title_text == "Manage Your Users":
        open_user_management(content_frame)
        return

    if title_text == "Manage Your User":
        open_user_management(content_frame)
        return

    # =====================================================
    # CHANGE PASSWORD
    # =====================================================

    if title_text == "Change Password":
        security_settings_page(content_frame)
        return

    # =====================================================
    # MY PROFILE
    # =====================================================

    if title_text == "My Profile":
        user_profile_page(content_frame)
        return

    # =====================================================
    # REQUEST UPDATE
    # =====================================================

    if title_text == "Request Information Update":
        request_information_update_page(content_frame)
        return

    # =====================================================
    # ADMIN PROFILE
    # =====================================================

    if title_text == "Admin Profile":
        admin_profile_page(content_frame)
        return

    # =====================================================
    # DELETE RECORDS
    # =====================================================

    elif title_text == "Delete Records":

        delete_records_page(content_frame)
        return

    # =====================================================
    # FACE RECOGNITION
    # =====================================================

    if title_text == "Start Face Recognition":

        start_face_recognition(content_frame)

        return