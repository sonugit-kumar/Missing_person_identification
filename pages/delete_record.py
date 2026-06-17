# import customtkinter as ctk

# from components.config import *

# def delete_records_page(content_frame):
 
#     title = ctk.CTkLabel(
#         content_frame,
#         text="Delete Records",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#         )
#     title.pack(anchor="w", padx=40, pady=(40, 10))

#     delete_frame = ctk.CTkFrame(
#         content_frame,
#         fg_color=CARD_COLOR,
#         corner_radius=20
#         )
#     delete_frame.pack(
#         fill="both",
#         expand=True,
#         padx=40,
#         pady=30
#         )

#     search_entry = ctk.CTkEntry(
#         delete_frame,
#         width=500,
#         height=50,
#         placeholder_text="Enter Person ID"
#         )
#     search_entry.pack(pady=20)

#     search_btn = ctk.CTkButton(
#         delete_frame,
#         text="Search Record",
#         width=220,
#         height=45,
#         fg_color=BLUE,
#         hover_color=BLUE_HOVER
#         )
#     search_btn.pack(pady=10)

#     warning = ctk.CTkLabel(
#         delete_frame,
#         text="⚠ This action will permanently delete the record",
#         font=("Segoe UI", 18, "bold"),
#         text_color="orange"
#         )
#     warning.pack(pady=30)

#     delete_btn = ctk.CTkButton(
#         delete_frame,
#         text="🗑 Delete Record",
#         width=300,
#         height=55,
#         fg_color="#dc2626",
#         hover_color="#b91c1c"
#         )
#     delete_btn.pack(pady=20)
    
    
#     content_frame.bind(
#         "<Button-1>",
#         lambda event: content_frame.focus_set()
#     )

#     return


import customtkinter as ctk
import pyodbc

from tkinter import messagebox

from components.config import *
from pages.view_all_record import view_all_record


def delete_records_page(content_frame):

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
        text="Delete Records",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(40, 10))

    # =====================================================
    # MAIN FRAME
    # =====================================================

    delete_frame = ctk.CTkFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )

    delete_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=30
    )

    # =====================================================
    # SEARCH ENTRY
    # =====================================================

    search_entry = ctk.CTkEntry(
        delete_frame,
        width=500,
        height=50,
        placeholder_text="Enter Person ID"
    )

    search_entry.pack(pady=20)

    # =====================================================
    # RECORD INFO LABEL
    # =====================================================

    record_label = ctk.CTkLabel(
        delete_frame,
        text="",
        font=("Segoe UI", 18, "bold"),
        text_color="#38bdf8"
    )

    record_label.pack(pady=15)

    # =====================================================
    # SEARCH FUNCTION
    # =====================================================

    def search_record():

        person_id = search_entry.get()
        person_id = person_id.replace("MP", "")
        person_id = str(int(person_id) - 100)  
        

        conn = pyodbc.connect(
            r'DRIVER={SQL Server};'
            r'SERVER=SONU\MSSQLSERVER01;'
            r'DATABASE=MissingPersonDB;'
            r'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()

        cursor.execute("""
        SELECT
           full_name,
            age,
            gender,
            location,
            contact,
            status

        FROM missing_persons
        WHERE id = ?
        """, (
            person_id,
        ))

        row = cursor.fetchone()

        conn.close()

        if row:

            record_label.configure(
                text=(
                    f"Name: {row.full_name} | "
                    f"Age: {row.age} | "
                    f"Gender: {row.gender} | "
                    f"Location: {row.last_seen_location}"
                )
            )

            messagebox.showinfo(
                "Success",
                "Record Found"
            )

        else:

            record_label.configure(text="")

            messagebox.showwarning(
                "Not Found",
                "No Record Found"
            )

    # =====================================================
    # DELETE FUNCTION
    # =====================================================

    def delete_record():

        person_id = search_entry.get()

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this record?"
        )

        if not confirm:
            return

        conn = pyodbc.connect(
            r'DRIVER={SQL Server};'
            r'SERVER=SONU\MSSQLSERVER01;'
            r'DATABASE=MissingPersonDB;'
            r'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()

        cursor.execute("""
        DELETE FROM missing_persons
        WHERE id = ?
        """, (
            person_id,
        ))

        conn.commit()

        conn.close()

        record_label.configure(text="")

        search_entry.delete(0, "end")

        messagebox.showinfo(
            "Deleted",
            "Record Deleted Successfully"
        )

    # =====================================================
    # SEARCH BUTTON
    # =====================================================

    search_btn = ctk.CTkButton(
        delete_frame,
        text="Search Record",
        width=220,
        height=45,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        command=search_record
    )

    search_btn.pack(pady=10)

    # =====================================================
    # WARNING LABEL
    # =====================================================

    warning = ctk.CTkLabel(
        delete_frame,
        text="⚠ This action will permanently delete the record",
        font=("Segoe UI", 18, "bold"),
        text_color="orange"
    )

    warning.pack(pady=30)

    # =====================================================
    # DELETE BUTTON
    # =====================================================

    delete_btn = ctk.CTkButton(
        delete_frame,
        text="🗑 Delete Record",
        width=300,
        height=55,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        command=delete_record
    )

    delete_btn.pack(pady=20)

    # =====================================================
    # REMOVE FOCUS
    # =====================================================

    content_frame.bind(
        "<Button-1>",
        lambda event: content_frame.focus_set()
    )

    return
    