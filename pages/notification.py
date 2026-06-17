# import customtkinter as ctk

# from components.config import *


# def notifications_page(content_frame):

#     # =========================================
#     # CLEAR OLD CONTENT
#     # =========================================

#     for widget in content_frame.winfo_children():
#         widget.destroy()

#     # =========================================
#     # PAGE TITLE
#     # =========================================

#     title = ctk.CTkLabel(
#         content_frame,
#         text="Notifications Center",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#     )
#     title.pack(anchor="w", padx=40, pady=(35, 5))

#     subtitle = ctk.CTkLabel(
#         content_frame,
#         text="Track recent alerts, activities and system updates",
#         font=("Segoe UI", 17),
#         text_color=SUBTEXT
#     )
#     subtitle.pack(anchor="w", padx=40)

#     # =========================================
#     # TOP BAR
#     # =========================================

#     top_frame = ctk.CTkFrame(
#         content_frame,
#         fg_color=CARD_COLOR,
#         corner_radius=18,
#         height=90
#     )
#     top_frame.pack(fill="x", padx=35, pady=(25, 20))

#     top_frame.pack_propagate(False)

#     total_label = ctk.CTkLabel(
#         top_frame,
#         text="🔔  Total Notifications : 06",
#         font=("Segoe UI", 22, "bold"),
#         text_color="white"
#     )
#     total_label.place(x=25, rely=0.5, anchor="w")

#     # =========================================
#     # SEARCH BAR
#     # =========================================

#     search_frame = ctk.CTkFrame(
#         top_frame,
#         fg_color="transparent"
#     )
#     search_frame.place(relx=0.97, rely=0.5, anchor="e")

#     search_entry = ctk.CTkEntry(
#         search_frame,
#         width=240,
#         height=42,
#         placeholder_text="Search notifications...",
#         corner_radius=12,
#         font=("Segoe UI", 14),
#         border_width=1,
#         border_color="#475569"
#     )
#     search_entry.pack(side="left", padx=(0, 8))

#     search_btn = ctk.CTkButton(
#         search_frame,
#         text="🔍",
#         width=42,
#         height=42,
#         fg_color="#dc2626",
#         hover_color="#b91c1c",
#         corner_radius=12,
#         font=("Segoe UI Emoji", 16)
#     )
#     search_btn.pack(side="left")

#     # =========================================
#     # REMOVE ENTRY CURSOR FOCUS
#     # =========================================

#     content_frame.bind(
#         "<Button-1>",
#         lambda event: content_frame.focus_set()
#     )

#     # =========================================
#     # SCROLLABLE AREA
#     # =========================================

#     notifications_frame = ctk.CTkScrollableFrame(
#         content_frame,
#         fg_color=BG_COLOR
#     )
#     notifications_frame.pack(
#         fill="both",
#         expand=True,
#         padx=30,
#         pady=(0, 20)
#     )

#     # =========================================
#     # NOTIFICATIONS DATA
#     # =========================================

#     notifications = [

#         (
#             "🔴",
#             "Face Match Detected",
#             "Possible face match detected by AI system.",
#             "2 min ago",
#             "#ef4444"
#         ),

#         (
#             "🟢",
#             "New User Registered",
#             "A new user account was created.",
#             "10 min ago",
#             "#22c55e"
#         ),

#         (
#             "🟡",
#             "Complaint Submitted",
#             "New missing person complaint submitted.",
#             "25 min ago",
#             "#f59e0b"
#         ),

#         (
#             "🔵",
#             "Camera Connected",
#             "Live camera connected successfully.",
#             "40 min ago",
#             "#3b82f6"
#         ),

#         (
#             "⚠️",
#             "Pending Update Request",
#             "Admin approval required for update.",
#             "1 hour ago",
#             "#f97316"
#         ),

#         (
#             "✅",
#             "Record Updated",
#             "Missing person record updated.",
#             "2 hours ago",
#             "#10b981"
#         )

#     ]

#     # =========================================
#     # CREATE NOTIFICATION CARDS
#     # =========================================

#     for icon, title_text, desc, time_text, color in notifications:

#         card = ctk.CTkFrame(
#             notifications_frame,
#             fg_color=CARD_COLOR,
#             corner_radius=16,
#             height=88,
#             border_width=1,
#             border_color="#334155"
#         )
#         card.pack(fill="x", pady=8, padx=5)

#         card.pack_propagate(False)

#         # =====================================
#         # ICON BOX
#         # =====================================

#         icon_frame = ctk.CTkFrame(
#             card,
#             width=52,
#             height=52,
#             fg_color=color,
#             corner_radius=14
#         )
#         icon_frame.place(x=18, rely=0.5, anchor="w")

#         icon_frame.pack_propagate(False)

#         icon_label = ctk.CTkLabel(
#             icon_frame,
#             text=icon,
#             font=("Segoe UI Emoji", 22)
#         )
#         icon_label.place(relx=0.5, rely=0.5, anchor="center")

#         # =====================================
#         # TITLE
#         # =====================================

#         title_label = ctk.CTkLabel(
#             card,
#             text=title_text,
#             font=("Segoe UI", 16, "bold"),
#             text_color="white"
#         )
#         title_label.place(x=85, y=18)

#         # =====================================
#         # DESCRIPTION
#         # =====================================

#         desc_label = ctk.CTkLabel(
#             card,
#             text=desc,
#             font=("Segoe UI", 12),
#             text_color="#cbd5e1"
#         )
#         desc_label.place(x=85, y=45)

#         # =====================================
#         # TIME
#         # =====================================

#         time_label = ctk.CTkLabel(
#             card,
#             text=time_text,
#             font=("Segoe UI", 12, "bold"),
#             text_color=color
#         )
#         time_label.place(relx=0.96, y=20, anchor="e")

#         # =====================================
#         # STATUS DOT
#         # =====================================

#         dot = ctk.CTkFrame(
#             card,
#             width=10,
#             height=10,
#             fg_color=color,
#             corner_radius=50
#         )
#         dot.place(relx=0.96, y=48, anchor="e")



import customtkinter as ctk
import pyodbc

from tkinter import messagebox

from components.config import *


def notifications_page(content_frame):

    # =========================================
    # CLEAR OLD CONTENT
    # =========================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =========================================
    # PAGE TITLE
    # =========================================

    title = ctk.CTkLabel(
        content_frame,
        text="Notifications Center",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )
    title.pack(anchor="w", padx=40, pady=(35, 5))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Track recent alerts, activities and system updates",
        font=("Segoe UI", 17),
        text_color=SUBTEXT
    )
    subtitle.pack(anchor="w", padx=40)

    # =========================================
    # DATABASE CONNECTION
    # =========================================

    conn = pyodbc.connect(
        r'DRIVER={SQL Server};'
        r'SERVER=SONU\MSSQLSERVER01;'
        r'DATABASE=MissingPersonDB;'
        r'Trusted_Connection=yes;'
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        person_name,
        message,
        location,
        detected_time
    FROM notifications
    ORDER BY detected_time DESC
    """)

    notifications = cursor.fetchall()

    conn.close()

    # =========================================
    # TOP BAR
    # =========================================

    top_frame = ctk.CTkFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=18,
        height=90
    )
    top_frame.pack(fill="x", padx=35, pady=(25, 20))

    top_frame.pack_propagate(False)

    total_label = ctk.CTkLabel(
        top_frame,
        text=f"🔔  Total Notifications : {len(notifications)}",
        font=("Segoe UI", 22, "bold"),
        text_color="white"
    )
    total_label.place(x=25, rely=0.5, anchor="w")

    # =========================================
    # SEARCH FUNCTION
    # =========================================

    def search_notification():

        search_value = search_entry.get().lower()

        for widget in notifications_frame.winfo_children():
            widget.destroy()

        conn = pyodbc.connect(
            r'DRIVER={SQL Server};'
            r'SERVER=SONU\MSSQLSERVER01;'
            r'DATABASE=MissingPersonDB;'
            r'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
            id,
            person_name,
            message,
            location,
            detected_time
        FROM notifications
        WHERE
            person_name LIKE ?
            OR message LIKE ?
        ORDER BY detected_time DESC
        """, (
            f'%{search_value}%',
            f'%{search_value}%'
        ))

        results = cursor.fetchall()

        conn.close()

        if not results:

            messagebox.showwarning(
                "Not Found",
                "No Notification Found"
            )

        show_notifications(results)

    # =========================================
    # SEARCH BAR
    # =========================================

    search_frame = ctk.CTkFrame(
        top_frame,
        fg_color="transparent"
    )
    search_frame.place(relx=0.97, rely=0.5, anchor="e")

    search_entry = ctk.CTkEntry(
        search_frame,
        width=240,
        height=42,
        placeholder_text="Search notifications...",
        corner_radius=12,
        font=("Segoe UI", 14),
        border_width=1,
        border_color="#475569"
    )
    search_entry.pack(side="left", padx=(0, 8))

    search_btn = ctk.CTkButton(
        search_frame,
        text="🔍",
        width=42,
        height=42,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        corner_radius=12,
        font=("Segoe UI Emoji", 16),
        command=search_notification
    )
    search_btn.pack(side="left")

    # =========================================
    # REMOVE ENTRY CURSOR FOCUS
    # =========================================

    content_frame.bind(
        "<Button-1>",
        lambda event: content_frame.focus_set()
    )

    # =========================================
    # SCROLLABLE AREA
    # =========================================

    notifications_frame = ctk.CTkScrollableFrame(
        content_frame,
        fg_color=BG_COLOR
    )

    notifications_frame.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=(0, 20)
    )

    # =========================================
    # DELETE FUNCTION
    # =========================================

    def delete_notification(notification_id):

        conn = pyodbc.connect(
            r'DRIVER={SQL Server};'
            r'SERVER=SONU\MSSQLSERVER01;'
            r'DATABASE=MissingPersonDB;'
            r'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()

        cursor.execute("""
        DELETE FROM notifications
        WHERE id = ?
        """, (
            notification_id,
        ))

        conn.commit()

        conn.close()

        notifications_page(content_frame)

    # =========================================
    # SHOW NOTIFICATIONS
    # =========================================

    def show_notifications(data):

        for row in data:

            icon = "🔴"
            color = "#ef4444"

            card = ctk.CTkFrame(
                notifications_frame,
                fg_color=CARD_COLOR,
                corner_radius=16,
                height=100,
                border_width=1,
                border_color="#334155"
            )

            card.pack(fill="x", pady=8, padx=5)

            card.pack_propagate(False)

            # =====================================
            # ICON BOX
            # =====================================

            icon_frame = ctk.CTkFrame(
                card,
                width=52,
                height=52,
                fg_color=color,
                corner_radius=14
            )

            icon_frame.place(x=18, rely=0.5, anchor="w")

            icon_frame.pack_propagate(False)

            icon_label = ctk.CTkLabel(
                icon_frame,
                text=icon,
                font=("Segoe UI Emoji", 22)
            )

            icon_label.place(relx=0.5, rely=0.5, anchor="center")

            # =====================================
            # TITLE
            # =====================================

            title_label = ctk.CTkLabel(
                card,
                text=f"Match Found : {row.person_name}",
                font=("Segoe UI", 16, "bold"),
                text_color="white"
            )

            title_label.place(x=85, y=15)

            # =====================================
            # DESCRIPTION
            # =====================================

            desc_label = ctk.CTkLabel(
                card,
                text=f"{row.message} | Location : {row.location}",
                font=("Segoe UI", 12),
                text_color="#cbd5e1"
            )

            desc_label.place(x=85, y=45)

            # =====================================
            # TIME
            # =====================================

            time_label = ctk.CTkLabel(
                card,
                text=str(row.detected_time),
                font=("Segoe UI", 12, "bold"),
                text_color=color
            )

            time_label.place(relx=0.96, y=20, anchor="e")

            # =====================================
            # DELETE BUTTON
            # =====================================

            delete_btn = ctk.CTkButton(
                card,
                text="Delete",
                width=80,
                height=32,
                fg_color="#dc2626",
                hover_color="#b91c1c",
                command=lambda id=row.id: delete_notification(id)
            )

            delete_btn.place(relx=0.95, y=60, anchor="e")

            # =====================================
            # STATUS DOT
            # =====================================

            dot = ctk.CTkFrame(
                card,
                width=10,
                height=10,
                fg_color=color,
                corner_radius=50
            )

            dot.place(relx=0.88, y=25, anchor="e")

    # =========================================
    # INITIAL LOAD
    # =========================================

    show_notifications(notifications)

    return