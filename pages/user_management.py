
# # pages/user_management.py

# import customtkinter as ctk
# from tkinter import messagebox


# # =========================================================
# # SAMPLE USERS DATA
# # =========================================================

# users = [

#     {
#         "name": "raju",
#         "email": "raju@gmail.com",
#         "status": "Approved"
#     },

#     {
#         "name": "Ravi",
#         "email": "ravi@gmail.com",
#         "status": "Pending"
#     },

#     {
#         "name": "Ravin",
#         "email": "sara@gmail.com",
#         "status": "Blocked"
#     },

#     {
#         "name": "John Smith",
#         "email": "john@gmail.com",
#         "status": "Pending"
#     }
# ]


# # =========================================================
# # USER MANAGEMENT PAGE
# # =========================================================

# def open_user_management(content_frame):

#     # CLEAR OLD CONTENT

#     for widget in content_frame.winfo_children():
#         widget.destroy()

#     # =====================================================
#     # REMOVE CURSOR FOCUS ISSUE
#     # =====================================================

#     content_frame.focus_set()

#     # =====================================================
#     # MAIN FRAME
#     # =====================================================

#     main_frame = ctk.CTkFrame(
#         content_frame,
#         fg_color="transparent"
#     )

#     main_frame.pack(
#         fill="both",
#         expand=True,
#         padx=20,
#         pady=20
#     )

#     # =====================================================
#     # PAGE TITLE
#     # =====================================================

#     title = ctk.CTkLabel(
#         main_frame,
#         text="👥 USER MANAGEMENT",
#         font=("Segoe UI", 32, "bold")
#     )

#     title.pack(anchor="w", pady=(0, 20))

#     # =====================================================
#     # SEARCH BAR
#     # =====================================================

#     search_frame = ctk.CTkFrame(
#         main_frame,
#         fg_color="#2574eb",
#         corner_radius=15,
#         height=60
#     )

#     search_frame.pack(
#         fill="x",
#         pady=(0, 20)
#     )

#     search_frame.pack_propagate(False)

#     # =====================================================
#     # SEARCH ICON
#     # =====================================================

#     search_icon = ctk.CTkLabel(
#         search_frame,
#         text="🔍",
#         font=("Segoe UI Emoji", 20)
#     )

#     search_icon.pack(
#         side="left",
#         padx=(15, 5)
#     )

#     # =====================================================
#     # SEARCH ENTRY
#     # =====================================================

#     search_entry = ctk.CTkEntry(
#         search_frame,
#         placeholder_text="Search User...",
#         width=280,
#         height=40,
#         font=("Segoe UI", 14),
#         corner_radius=12,
#         border_width=0
#     )

#     search_entry.pack(
#         side="left",
#         pady=10
#     )

#     # =====================================================
#     # CLICK OUTSIDE = REMOVE CURSOR
#     # =====================================================

#     def remove_focus(event):

#         widget = event.widget

#         if not isinstance(widget, ctk.CTkEntry):
#             content_frame.focus_set()

#     content_frame.bind("<Button-1>", remove_focus)
#     main_frame.bind("<Button-1>", remove_focus)
#     search_frame.bind("<Button-1>", remove_focus)

#     # =====================================================
#     # USER CONTAINER
#     # =====================================================

#     user_container = ctk.CTkScrollableFrame(
#         main_frame,
#         corner_radius=15
#     )

#     user_container.pack(
#         fill="both",
#         expand=True
#     )

#     # =====================================================
#     # USER CARDS
#     # =====================================================

#     for user in users:

#         card = ctk.CTkFrame(
#             user_container,
#             height=120,
#             corner_radius=15,
#             fg_color="#1f2937"
#         )

#         card.pack(
#             fill="x",
#             padx=10,
#             pady=10
#         )

#         # =================================================
#         # USER INFO
#         # =================================================

#         info_frame = ctk.CTkFrame(
#             card,
#             fg_color="transparent"
#         )

#         info_frame.pack(
#             side="left",
#             padx=20,
#             pady=15
#         )

#         name_label = ctk.CTkLabel(
#             info_frame,
#             text=user["name"],
#             font=("Segoe UI", 22, "bold")
#         )

#         name_label.pack(anchor="w")

#         email_label = ctk.CTkLabel(
#             info_frame,
#             text=user["email"],
#             font=("Segoe UI", 14)
#         )

#         email_label.pack(anchor="w")

#         status_label = ctk.CTkLabel(
#             info_frame,
#             text=f"Status : {user['status']}",
#             font=("Segoe UI", 14, "bold"),
#             text_color="#38bdf8"
#         )

#         status_label.pack(anchor="w")

#         # =================================================
#         # BUTTON FRAME
#         # =================================================

#         button_frame = ctk.CTkFrame(
#             card,
#             fg_color="transparent"
#         )

#         button_frame.pack(
#             side="right",
#             padx=20
#         )

#         # APPROVE BUTTON

#         approve_btn = ctk.CTkButton(
#             button_frame,
#             text="✔ Approve",
#             width=110,
#             fg_color="#14925A",
#             hover_color="#158072",
#             command=lambda u=user: approve_user(u, content_frame)
#         )

#         approve_btn.pack(
#             side="left",
#             padx=5
#         )

#         # BLOCK BUTTON

#         block_btn = ctk.CTkButton(
#             button_frame,
#             text="🚫 Block",
#             width=110,
#             fg_color="#8c0bf5",
#             hover_color="#d906cb",
#             command=lambda u=user: block_user(u, content_frame)
#         )

#         block_btn.pack(
#             side="left",
#             padx=5
#         )

#         # DELETE BUTTON

#         delete_btn = ctk.CTkButton(
#             button_frame,
#             text="🗑 Delete",
#             width=110,
#             fg_color="#26dcd6",
#             hover_color="#b91c1c",
#             command=lambda u=user: delete_user(u, content_frame)
#         )

#         delete_btn.pack(
#             side="left",
#             padx=5
#         )


# # =========================================================
# # APPROVE USER
# # =========================================================

# def approve_user(user, content_frame):

#     user["status"] = "Approved"

#     messagebox.showinfo(
#         "Success",
#         f"{user['name']} approved successfully."
#     )

#     open_user_management(content_frame)


# # =========================================================
# # BLOCK USER
# # =========================================================

# def block_user(user, content_frame):

#     user["status"] = "Blocked"

#     messagebox.showwarning(
#         "Blocked",
#         f"{user['name']} has been blocked."
#     )

#     open_user_management(content_frame)


# # =========================================================
# # DELETE USER
# # =========================================================

# def delete_user(user, content_frame):

#     confirm = messagebox.askyesno(
#         "Delete User",
#         f"Delete {user['name']} permanently?"
#     )

#     if confirm:

#         users.remove(user)

#         messagebox.showinfo(
#             "Deleted",
#             "User deleted successfully."
#         )

#         open_user_management(content_frame)


# pages/user_management.py

# pages/user_management.py

import customtkinter as ctk
import pyodbc

from tkinter import messagebox


# =========================================================
# USER MANAGEMENT PAGE
# =========================================================

def open_user_management(content_frame):

    # =====================================================
    # CLEAR OLD CONTENT
    # =====================================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # MAIN FRAME
    # =====================================================

    main_frame = ctk.CTkFrame(
        content_frame,
        fg_color="transparent"
    )

    main_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        main_frame,
        text="👥 USER MANAGEMENT",
        font=("Segoe UI", 32, "bold")
    )

    title.pack(
        anchor="w",
        pady=(0, 20)
    )

    # =====================================================
    # SCROLLABLE FRAME
    # =====================================================

    user_container = ctk.CTkScrollableFrame(
        main_frame,
        corner_radius=15
    )

    user_container.pack(
        fill="both",
        expand=True
    )

    # =====================================================
    # DATABASE CONNECTION
    # =====================================================

    try:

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
            full_name,
            age,
            gender,
            location,
            contact

        FROM update_requests

        """)

        rows = cursor.fetchall()

        conn.close()

        # =================================================
        # NO DATA
        # =================================================

        if not rows:

            no_data = ctk.CTkLabel(
                user_container,
                text="No Update Requests Found",
                font=("Segoe UI", 20, "bold")
            )

            no_data.pack(pady=50)

        # =================================================
        # SHOW CARDS
        # =================================================

        for row in rows:

            card = ctk.CTkFrame(
                user_container,
                fg_color="#1f2937",
                corner_radius=15,
                height=220
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            card.pack_propagate(False)

            # =============================================
            # INFO FRAME
            # =============================================

            info_frame = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            info_frame.pack(
                side="left",
                padx=20,
                pady=20
            )

            info_text = f"""

Person ID : {row.id}

Name : {row.full_name}

Age : {row.age}

Gender : {row.gender}

Location : {row.location}

Contact : {row.contact}

"""

            info_label = ctk.CTkLabel(
                info_frame,
                text=info_text,
                justify="left",
                font=("Segoe UI", 16)
            )

            info_label.pack(anchor="w")

            # =============================================
            # BUTTON FRAME
            # =============================================

            button_frame = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            button_frame.pack(
                side="right",
                padx=20
            )

            # =============================================
            # APPROVE BUTTON
            # =============================================

            approve_btn = ctk.CTkButton(
                button_frame,
                text="✔ Approve",
                width=120,
                fg_color="#16a34a",
                hover_color="#15803d",
                command=lambda pid=row.id:
                approve_request(pid, content_frame)
            )

            approve_btn.pack(
                pady=10
            )

            # =============================================
            # DELETE BUTTON
            # =============================================

            delete_btn = ctk.CTkButton(
                button_frame,
                text="🗑 Delete",
                width=120,
                fg_color="#dc2626",
                hover_color="#b91c1c",
                command=lambda pid=row.id:
                delete_request(pid, content_frame)
            )

            delete_btn.pack(
                pady=10
            )

    except Exception as e:

        error_label = ctk.CTkLabel(
            user_container,
            text=f"Database Error:\n{e}",
            font=("Segoe UI", 16, "bold"),
            text_color="red"
        )

        error_label.pack(pady=40)


# =========================================================
# APPROVE REQUEST
# =========================================================

def approve_request(id, content_frame):

    try:

        conn = pyodbc.connect(
            r'DRIVER={SQL Server};'
            r'SERVER=SONU\MSSQLSERVER01;'
            r'DATABASE=MissingPersonDB;'
            r'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()

        # =============================================
        # GET REQUEST DATA
        # =============================================

        cursor.execute("""

        SELECT
            full_name,
            age,
            gender,
            location,
            contact

        FROM update_requests

        WHERE id = ?

        """, (id,))

        data = cursor.fetchone()

        if data:

            # =========================================
            # UPDATE MAIN TABLE
            # =========================================

            cursor.execute("""

            UPDATE missing_persons

            SET
                full_name = ?,
                age = ?,
                gender = ?,
                location = ?,
                contact = ?

            WHERE id = ?

            """, (

                data.full_name,
                data.age,
                data.gender,
                data.location,
                data.contact,
                id

            ))

            # =========================================
            # DELETE REQUEST
            # =========================================

            cursor.execute("""

            DELETE FROM update_requests

            WHERE id = ?

            """, (id,))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Information Updated Successfully"
            )

        conn.close()

        open_user_management(content_frame)

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


# =========================================================
# DELETE REQUEST
# =========================================================

def delete_request(id, content_frame):

    try:

        conn = pyodbc.connect(
            r'DRIVER={SQL Server};'
            r'SERVER=SONU\MSSQLSERVER01;'
            r'DATABASE=MissingPersonDB;'
            r'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()

        cursor.execute("""

        DELETE FROM update_requests

        WHERE id = ?

        """, (id,))

        conn.commit()

        conn.close()

        messagebox.showinfo(
            "Deleted",
            "Request Deleted Successfully"
        )

        open_user_management(content_frame)

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )