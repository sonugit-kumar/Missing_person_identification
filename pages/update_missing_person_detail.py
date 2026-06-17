# import customtkinter as ctk
# from components.config import *
# def update_missing_person(content_frame):
    
#      title = ctk.CTkLabel(
#         content_frame,
#         text="Update Person Details",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#         )
#      title.pack(anchor="w", padx=40, pady=(40, 10))

#      subtitle = ctk.CTkLabel(
#             content_frame,
#             text="Update missing person information",
#             font=("Segoe UI", 18),
#             text_color=SUBTEXT
#         )
#      subtitle.pack(anchor="w", padx=40)

#      update_frame = ctk.CTkScrollableFrame(
#             content_frame,
#             fg_color=CARD_COLOR,
#             corner_radius=20
#         )
#      update_frame.pack(
#             fill="both",
#             expand=True,
#             padx=40,
#             pady=30
#         )

#      search_entry = ctk.CTkEntry(
#             update_frame,
#             width=500,
#             height=50,
#             placeholder_text="Enter Person ID or Name"
#         )
#      search_entry.pack(pady=15)

#      search_btn = ctk.CTkButton(
#             update_frame,
#             text="Search Record",
#             width=220,
#             height=45,
#             fg_color=BLUE,
#             hover_color=BLUE_HOVER
#         )
#      search_btn.pack(pady=10)

#      fields = [
#             "Full Name",
#             "Age",
#             "Gender",
#             "Last Seen Location",
#             "Contact Number"
#         ]

#      for field in fields:

#             entry = ctk.CTkEntry(
#                 update_frame,
#                 width=600,
#                 height=50,
#                 placeholder_text=f"Update {field}"
#             )
#             entry.pack(pady=10)

#      update_btn = ctk.CTkButton(
#             update_frame,
#             text="Update Details",
#             width=300,
#             height=55,
#             fg_color=BLUE,
#             hover_color=BLUE_HOVER
#         )
#      update_btn.pack(pady=30)

#      return
    
    

     
import customtkinter as ctk
import pyodbc

from tkinter import messagebox

from components.config import *


def update_missing_person(content_frame):

    # =====================================================
    # CLEAR OLD CONTENT
    # =====================================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        content_frame,
        text="Update Person Details",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(40, 10))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Update missing person information",
        font=("Segoe UI", 18),
        text_color=SUBTEXT
    )

    subtitle.pack(anchor="w", padx=40)

    # =====================================================
    # MAIN FRAME
    # =====================================================

    update_frame = ctk.CTkScrollableFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )

    update_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=30
    )

    # =====================================================
    # SEARCH ENTRY
    # =====================================================

    search_entry = ctk.CTkEntry(
        update_frame,
        width=500,
        height=50,
        placeholder_text="Enter Person ID or Name"
    )

    search_entry.pack(pady=15)

    # =====================================================
    # FORM FIELDS
    # =====================================================

    full_name_entry = ctk.CTkEntry(
        update_frame,
        width=600,
        height=50,
        placeholder_text="Update Full Name"
    )

    full_name_entry.pack(pady=10)

    age_entry = ctk.CTkEntry(
        update_frame,
        width=600,
        height=50,
        placeholder_text="Update Age"
    )

    age_entry.pack(pady=10)

    gender_entry = ctk.CTkEntry(
        update_frame,
        width=600,
        height=50,
        placeholder_text="Update Gender"
    )

    gender_entry.pack(pady=10)

    location_entry = ctk.CTkEntry(
        update_frame,
        width=600,
        height=50,
        placeholder_text="Update Location"
    )

    location_entry.pack(pady=10)

    contact_entry = ctk.CTkEntry(
        update_frame,
        width=600,
        height=50,
        placeholder_text="Update Contact Number"
    )

    contact_entry.pack(pady=10)

    # =====================================================
    # SEARCH FUNCTION
    # =====================================================

    def search_record():

        value = search_entry.get()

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
                contact,
                status
            FROM missing_persons
            WHERE
                CAST(id AS VARCHAR) = ?
                OR full_name = ?
            """, (
                value,
                value
            ))

            row = cursor.fetchone()

            conn.close()

            if row:

                full_name_entry.delete(0, "end")
                full_name_entry.insert(0, row.full_name)

                age_entry.delete(0, "end")
                age_entry.insert(0, row.age)

                gender_entry.delete(0, "end")
                gender_entry.insert(0, row.gender)

                location_entry.delete(0, "end")
                location_entry.insert(0, row.location)

                contact_entry.delete(0, "end")
                contact_entry.insert(0, row.contact)

                messagebox.showinfo(
                    "Success",
                    "Record Found"
                )

            else:

                messagebox.showwarning(
                    "Not Found",
                    "No Record Found"
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # UPDATE FUNCTION
    # =====================================================

    def update_record():

        value = search_entry.get()

        full_name = full_name_entry.get()
        age = age_entry.get()
        gender = gender_entry.get()
        location = location_entry.get()
        contact = contact_entry.get()

        try:

            conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=SONU\MSSQLSERVER01;'
                r'DATABASE=MissingPersonDB;'
                r'Trusted_Connection=yes;'
            )

            cursor = conn.cursor()

            cursor.execute("""
            UPDATE missing_persons
            SET
                full_name = ?,
                age = ?,
                gender = ?,
                location = ?,
                contact = ?
            WHERE
                CAST(id AS VARCHAR) = ?
                OR full_name = ?
            """, (
                full_name,
                age,
                gender,
                location,
                contact,
                value,
                value
            ))

            conn.commit()

            conn.close()

            messagebox.showinfo(
                "Success",
                "Record Updated Successfully"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # SEARCH BUTTON
    # =====================================================

    search_btn = ctk.CTkButton(
        update_frame,
        text="Search Record",
        width=220,
        height=45,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        command=search_record
    )

    search_btn.pack(pady=10)

    # =====================================================
    # UPDATE BUTTON
    # =====================================================

    update_btn = ctk.CTkButton(
        update_frame,
        text="Update Details",
        width=300,
        height=55,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        command=update_record
    )

    update_btn.pack(pady=30)

    return