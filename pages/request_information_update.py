# import customtkinter as ctk

# from components.config import *


# def request_information_update_page(content_frame):

#     # =====================================================
#     # CLEAR OLD WIDGETS
#     # =====================================================

#     for widget in content_frame.winfo_children():
#         widget.destroy()

#     # =====================================================
#     # TITLE
#     # =====================================================

#     title = ctk.CTkLabel(
#         content_frame,
#         text="Request Information Update",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#     )

#     title.pack(anchor="w", padx=40, pady=(30, 5))

#     subtitle = ctk.CTkLabel(
#         content_frame,
#         text="Send request to update missing person information",
#         font=("Segoe UI", 18),
#         text_color=SUBTEXT
#     )

#     subtitle.pack(anchor="w", padx=40)

#     # =====================================================
#     # MAIN FRAME
#     # =====================================================

#     main_frame = ctk.CTkScrollableFrame(
#         content_frame,
#         fg_color=CARD_COLOR,
#         corner_radius=20
#     )

#     main_frame.pack(
#         fill="both",
#         expand=True,
#         padx=40,
#         pady=30
#     )

#     # =====================================================
#     # FORM FIELDS
#     # =====================================================

#     fields = [

#         "Person ID",
#         "Person Name",
#         "Requested By",
#         "Contact Number",
#         "Email Address"

#     ]

#     for field in fields:

#         entry = ctk.CTkEntry(
#             main_frame,
#             width=550,
#             height=50,
#             placeholder_text=field,
#             corner_radius=12,
#             font=("Segoe UI", 15)
#         )

#         entry.pack(pady=12)

#     # =====================================================
#     # UPDATE DETAILS LABEL
#     # =====================================================

#     update_label = ctk.CTkLabel(
#         main_frame,
#         text="Update Information",
#         font=("Segoe UI", 18, "bold")
#     )

#     update_label.pack(anchor="w", padx=40, pady=(20, 10))

#     # =====================================================
#     # TEXTBOX
#     # =====================================================

#     update_box = ctk.CTkTextbox(
#      main_frame,
#      width=700,
#      height=120,
#      font=("Segoe UI", 14)
#     )

#     update_box.pack(pady=10)

#     update_box.insert(
#         "0.0",
#         "Enter updated information request..."
#     )

#     # =====================================================
#     # BUTTON FRAME
#     # =====================================================

#     btn_frame = ctk.CTkFrame(
#         main_frame,
#         fg_color="transparent"
#     )

#     btn_frame.pack(pady=30)

#     # =====================================================
#     # SUBMIT BUTTON
#     # =====================================================

#     submit_btn = ctk.CTkButton(
#         btn_frame,
#         text="Submit Request",
#         width=220,
#         height=50,
#         fg_color="#2563eb",
#         hover_color="#1d4ed8",
#         corner_radius=12,
#         font=("Segoe UI", 15, "bold")
#     )

#     submit_btn.pack(side="left", padx=10)

#     # =====================================================
#     # CLEAR BUTTON
#     # =====================================================

#     clear_btn = ctk.CTkButton(
#         btn_frame,
#         text="Clear Form",
#         width=220,
#         height=50,
#         fg_color="#dc2626",
#         hover_color="#b91c1c",
#         corner_radius=12,
#         font=("Segoe UI", 15, "bold")
#     )

#     clear_btn.pack(side="left", padx=10)


import customtkinter as ctk
import pyodbc

from tkinter import messagebox

from components.config import *


def request_information_update_page(content_frame):

    # =====================================================
    # CLEAR OLD WIDGETS
    # =====================================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # REMOVE CURSOR FOCUS ISSUE
    # =====================================================

    content_frame.focus_set()

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        content_frame,
        text="Request Information Update",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(30, 5))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Send request to update missing person information",
        font=("Segoe UI", 18),
        text_color=SUBTEXT
    )

    subtitle.pack(anchor="w", padx=40)

    # =====================================================
    # MAIN FRAME
    # =====================================================

    main_frame = ctk.CTkScrollableFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )

    main_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=30
    )

    # =====================================================
    # FORM ENTRIES
    # =====================================================

    person_id_entry = ctk.CTkEntry(
        main_frame,
        width=550,
        height=50,
        placeholder_text="Person ID",
        corner_radius=12,
        font=("Segoe UI", 15)
    )
    person_id_entry.pack(pady=12)

    name_entry = ctk.CTkEntry(
        main_frame,
        width=550,
        height=50,
        placeholder_text="Person Name",
        corner_radius=12,
        font=("Segoe UI", 15)
    )
    name_entry.pack(pady=12)

    age_entry = ctk.CTkEntry(
        main_frame,
        width=550,
        height=50,
        placeholder_text="Age",
        corner_radius=12,
        font=("Segoe UI", 15)
    )
    age_entry.pack(pady=12)

    gender_entry = ctk.CTkEntry(
        main_frame,
        width=550,
        height=50,
        placeholder_text="Gender",
        corner_radius=12,
        font=("Segoe UI", 15)
    )
    gender_entry.pack(pady=12)

    location_entry = ctk.CTkEntry(
        main_frame,
        width=550,
        height=50,
        placeholder_text="Location",
        corner_radius=12,
        font=("Segoe UI", 15)
    )
    location_entry.pack(pady=12)

    contact_entry = ctk.CTkEntry(
        main_frame,
        width=550,
        height=50,
        placeholder_text="Contact Number",
        corner_radius=12,
        font=("Segoe UI", 15)
    )
    contact_entry.pack(pady=12)

    # =====================================================
    # UPDATE INFORMATION LABEL
    # =====================================================

    update_label = ctk.CTkLabel(
        main_frame,
        text="Update Information",
        font=("Segoe UI", 18, "bold")
    )

    update_label.pack(
        anchor="w",
        padx=40,
        pady=(20, 10)
    )

    # =====================================================
    # TEXTBOX
    # =====================================================

    update_box = ctk.CTkTextbox(
        main_frame,
        width=700,
        height=120,
        font=("Segoe UI", 14)
    )

    update_box.pack(pady=10)

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    btn_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    btn_frame.pack(pady=30)

    # =====================================================
    # SUBMIT FUNCTION
    # =====================================================

    def submit_request():

        try:

            conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=SONU\MSSQLSERVER01;'
                r'DATABASE=MissingPersonDB;'
                r'Trusted_Connection=yes;'
            )

            cursor = conn.cursor()

            cursor.execute("""

            INSERT INTO update_requests (

                person_id,
                full_name,
                age,
                gender,
                location,
                contact,
                update_message

            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            """, (

                person_id_entry.get(),
                name_entry.get(),
                age_entry.get(),
                gender_entry.get(),
                location_entry.get(),
                contact_entry.get(),
                update_box.get("0.0", "end").strip()

            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Request Submitted Successfully"
            )

            clear_form()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # CLEAR FUNCTION
    # =====================================================

    def clear_form():

        person_id_entry.delete(0, "end")
        name_entry.delete(0, "end")
        age_entry.delete(0, "end")
        gender_entry.delete(0, "end")
        location_entry.delete(0, "end")
        contact_entry.delete(0, "end")
        update_box.delete("0.0", "end")

    # =====================================================
    # SUBMIT BUTTON
    # =====================================================

    submit_btn = ctk.CTkButton(
        btn_frame,
        text="Submit Request",
        width=220,
        height=50,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=12,
        font=("Segoe UI", 15, "bold"),
        command=submit_request
    )

    submit_btn.pack(side="left", padx=10)

    # =====================================================
    # CLEAR BUTTON
    # =====================================================

    clear_btn = ctk.CTkButton(
        btn_frame,
        text="Clear Form",
        width=220,
        height=50,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        corner_radius=12,
        font=("Segoe UI", 15, "bold"),
        command=clear_form
    )

    clear_btn.pack(side="left", padx=10)

    # =====================================================
    # REMOVE CURSOR WHEN CLICK OUTSIDE
    # =====================================================

    def remove_focus(event):

        widget = event.widget

        if not isinstance(widget, (ctk.CTkEntry, ctk.CTkTextbox)):
            content_frame.focus_set()

    content_frame.bind(
        "<Button-1>",
        remove_focus
    )

    main_frame.bind(
        "<Button-1>",
        remove_focus
    )