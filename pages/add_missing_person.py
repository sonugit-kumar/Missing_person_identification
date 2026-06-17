# import customtkinter as ctk

# from components.config import *


# def add_missing_person_page(content_frame):

#     # =====================================================
#     # REMOVE CURSOR FOCUS ISSUE
#     # =====================================================

#     content_frame.focus_set()

#     title = ctk.CTkLabel(
#         content_frame,
#         text="Add Missing Person",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#     )
#     title.pack(anchor="w", padx=40, pady=(40, 10))

#     subtitle = ctk.CTkLabel(
#         content_frame,
#         text="Upload and manage missing person details",
#         font=("Segoe UI", 18),
#         text_color=SUBTEXT
#     )
#     subtitle.pack(anchor="w", padx=40)

#     # =====================================================
#     # MAIN FORM FRAME
#     # =====================================================

#     form_frame = ctk.CTkScrollableFrame(
#         content_frame,
#         fg_color=CARD_COLOR,
#         corner_radius=20
#     )
#     form_frame.pack(
#         fill="both",
#         expand=True,
#         padx=40,
#         pady=30
#     )

#     # =====================================================
#     # ENTRY FIELDS
#     # =====================================================

#     fields = [

#         "Full Name",
#         "Age",
#         "Gender",
#         "Last Seen Location",
#         "Date Missing",
#         "Contact Number",
#         "Guardian Name",
#         "Address"
#     ]

#     for field in fields:

#         entry = ctk.CTkEntry(
#             form_frame,
#             width=600,
#             height=50,
#             placeholder_text=field,
#             corner_radius=12,
#             font=("Segoe UI", 14)
#         )
#         entry.pack(pady=10)

#     # =====================================================
#     # DESCRIPTION
#     # =====================================================

#     desc_label = ctk.CTkLabel(
#         form_frame,
#         text="Person Description",
#         font=("Segoe UI", 18, "bold")
#     )
#     desc_label.pack(anchor="w", padx=20, pady=(20, 10))

#     description_box = ctk.CTkTextbox(
#         form_frame,
#         width=600,
#         height=140,
#         corner_radius=12,
#         font=("Segoe UI", 14)
#     )
#     description_box.pack(pady=10)

#     description_box.insert(
#         "0.0",
#         "Enter complete description about the missing person..."
#     )

#     # =====================================================
#     # CLICK OUTSIDE = REMOVE CURSOR
#     # =====================================================

#     def remove_focus(event):

#         widget = event.widget

#         if not isinstance(widget, (ctk.CTkEntry, ctk.CTkTextbox)):
#             content_frame.focus_set()

#     content_frame.bind("<Button-1>", remove_focus)
#     form_frame.bind("<Button-1>", remove_focus)

#     # =====================================================
#     # IMAGE SECTION
#     # =====================================================

#     image_frame = ctk.CTkFrame(
#         form_frame,
#         fg_color="#334155",
#         corner_radius=15,
#         height=180
#     )
#     image_frame.pack(
#         fill="x",
#         pady=25,
#         padx=10
#     )

#     image_frame.pack_propagate(False)

#     image_title = ctk.CTkLabel(
#         image_frame,
#         text="Upload Missing Person Image",
#         font=("Segoe UI", 20, "bold")
#     )
#     image_title.pack(pady=(25, 10))

#     image_subtitle = ctk.CTkLabel(
#         image_frame,
#         text="Supported formats: JPG, PNG",
#         font=("Segoe UI", 14),
#         text_color=SUBTEXT
#     )
#     image_subtitle.pack()

#     # =====================================================
#     # UPLOAD BUTTON
#     # =====================================================

#     upload_btn = ctk.CTkButton(
#         image_frame,
#         text="📷 Choose Image",
#         width=220,
#         height=45,
#         fg_color="#475569",
#         hover_color="#64748b",
#         corner_radius=12,
#         font=("Segoe UI", 15, "bold")
#     )
#     upload_btn.pack(pady=20)

#     # =====================================================
#     # SUBMIT BUTTON
#     # =====================================================

#     submit_btn = ctk.CTkButton(
#         form_frame,
#         text="Submit Missing Person Report",
#         width=350,
#         height=55,
#         fg_color=BLUE,
#         hover_color=BLUE_HOVER,
#         corner_radius=15,
#         font=("Segoe UI", 17, "bold")
#     )
#     submit_btn.pack(pady=30)

#     return

import customtkinter as ctk
import pyodbc
from tkinter import filedialog, messagebox

from components.config import *


# =========================================================
# ADD MISSING PERSON PAGE
# =========================================================

def add_missing_person_page(content_frame):

    # =====================================================
    # CLEAR OLD CONTENT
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
        text="Add Missing Person",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(30, 5))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Upload and manage missing person details",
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
    # NAME
    # =====================================================

    name_entry = ctk.CTkEntry(
        main_frame,
        width=500,
        height=50,
        placeholder_text="Full Name",
        font=("Segoe UI", 15),
        corner_radius=12
    )

    name_entry.pack(pady=12)

    # =====================================================
    # AGE
    # =====================================================

    age_entry = ctk.CTkEntry(
        main_frame,
        width=500,
        height=50,
        placeholder_text="Age",
        font=("Segoe UI", 15),
        corner_radius=12
    )

    age_entry.pack(pady=12)

    # =====================================================
    # GENDER
    # =====================================================

    gender_entry = ctk.CTkEntry(
        main_frame,
        width=500,
        height=50,
        placeholder_text="Gender",
        font=("Segoe UI", 15),
        corner_radius=12
    )

    gender_entry.pack(pady=12)

    # =====================================================
    # LOCATION
    # =====================================================

    location_entry = ctk.CTkEntry(
        main_frame,
        width=500,
        height=50,
        placeholder_text="Location",
        font=("Segoe UI", 15),
        corner_radius=12
    )

    location_entry.pack(pady=12)

    # =====================================================
    # CONTACT
    # =====================================================

    contact_entry = ctk.CTkEntry(
        main_frame,
        width=500,
        height=50,
        placeholder_text="Contact Number",
        font=("Segoe UI", 15),
        corner_radius=12
    )

    contact_entry.pack(pady=12)

    # =====================================================
    # DESCRIPTION LABEL
    # =====================================================

    description_label = ctk.CTkLabel(
        main_frame,
        text="Person Description",
        font=("Segoe UI", 18, "bold")
    )

    description_label.pack(anchor="w", padx=40, pady=(20, 10))

    # =====================================================
    # DESCRIPTION BOX
    # =====================================================

    description_box = ctk.CTkTextbox(
        main_frame,
        width=700,
        height=120,
        font=("Segoe UI", 14)
    )

    description_box.pack(pady=10)

    description_box.insert(
        "0.0",
        "Enter complete description about the missing person..."
    )

    # =====================================================
    # IMAGE PATH
    # =====================================================

    image_path = ""

    # =====================================================
    # IMAGE SECTION
    # =====================================================

    image_frame = ctk.CTkFrame(
        main_frame,
        fg_color="#374151",
        corner_radius=15,
        height=180
    )

    image_frame.pack(
        fill="x",
        padx=20,
        pady=20
    )

    image_frame.pack_propagate(False)

    image_label = ctk.CTkLabel(
        image_frame,
        text="Upload Missing Person Image",
        font=("Segoe UI", 22, "bold")
    )

    image_label.pack(pady=(25, 10))

    support_label = ctk.CTkLabel(
        image_frame,
        text="Supported formats: JPG, PNG",
        font=("Segoe UI", 14),
        text_color="lightgray"
    )

    support_label.pack()

    # =====================================================
    # CHOOSE IMAGE FUNCTION
    # =====================================================

    def choose_image():

        nonlocal image_path

        file = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.jpg *.png *.jpeg")
            ]
        )

        if file:

            image_path = file

            messagebox.showinfo(
                "Selected",
                "Image Selected Successfully"
            )

    # =====================================================
    # IMAGE BUTTON
    # =====================================================

    image_btn = ctk.CTkButton(
        image_frame,
        text="📂 Choose Image",
        width=220,
        height=45,
        fg_color="#4b5563",
        hover_color="#374151",
        command=choose_image
    )

    image_btn.pack(pady=15)

    # =====================================================
    # SUBMIT FUNCTION
    # =====================================================

    def submit_data():

        try:

            conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=SONU\MSSQLSERVER01;'
                r'DATABASE=MissingPersonDB;'
                r'Trusted_Connection=yes;'
            )

            cursor = conn.cursor()

            cursor.execute("""

            INSERT INTO missing_persons (

                full_name,
                age,
                gender,
                location,
                contact,
                status

            )

            VALUES (?, ?, ?, ?, ?, ?)

            """, (

                name_entry.get(),
                age_entry.get(),
                gender_entry.get(),
                location_entry.get(),
                contact_entry.get(),
                "Searching"

            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Missing Person Added Successfully"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    button_frame.pack(pady=30)

    # =====================================================
    # SUBMIT BUTTON
    # =====================================================

    submit_btn = ctk.CTkButton(
        button_frame,
        text="Submit Missing Person Report",
        width=300,
        height=55,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        font=("Segoe UI", 16, "bold"),
        corner_radius=12,
        command=submit_data
    )

    submit_btn.pack(side="left", padx=10)

    # =====================================================
    # CLEAR FUNCTION
    # =====================================================

    def clear_form():

        name_entry.delete(0, "end")
        age_entry.delete(0, "end")
        gender_entry.delete(0, "end")
        location_entry.delete(0, "end")
        contact_entry.delete(0, "end")
        description_box.delete("0.0", "end")

    # =====================================================
    # CLEAR BUTTON
    # =====================================================

    clear_btn = ctk.CTkButton(
        button_frame,
        text="Clear Form",
        width=220,
        height=55,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        font=("Segoe UI", 16, "bold"),
        corner_radius=12,
        command=clear_form
    )

    clear_btn.pack(side="left", padx=10)
