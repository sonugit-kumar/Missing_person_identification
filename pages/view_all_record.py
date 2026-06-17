# import customtkinter as ctk
# from components.config import *
# def view_all_record(content_frame):

#     title = ctk.CTkLabel(
#         content_frame,
#         text="All Missing Person Records",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#     )
#     title.pack(anchor="w", padx=40, pady=(35, 8))

#     subtitle = ctk.CTkLabel(
#         content_frame,
#         text="Manage and monitor all registered missing person data",
#         font=("Segoe UI", 18),
#         text_color=SUBTEXT
#         )
#     subtitle.pack(anchor="w", padx=40)

#     # =====================================================
#     # TOP BAR
#     # =====================================================

#     top_bar = ctk.CTkFrame(
#         content_frame,
#         fg_color="transparent"
#         )
#     top_bar.pack(fill="x", padx=35, pady=(20, 10))

#     search_entry = ctk.CTkEntry(
#         top_bar,
#         width=320,
#         height=45,
#         placeholder_text="Search by Name or ID",
#         corner_radius=12
#         )
#     search_entry.pack(side="left")

#     search_btn = ctk.CTkButton(
#         top_bar,
#         text="🔍 Search",
#         width=130,
#         height=45,
#         fg_color=BLUE,
#         hover_color=BLUE_HOVER
#         )
#     search_btn.pack(side="left", padx=10)

#     refresh_btn = ctk.CTkButton(
#         top_bar,
#         text="⟳ Refresh",
#         width=130,
#         height=45,
#         fg_color="#334155",
#         hover_color="#475569"
#         )
#     refresh_btn.pack(side="right")

#     # =====================================================
#     # TABLE CONTAINER
#     # =====================================================

#     table_container = ctk.CTkScrollableFrame(
#         content_frame,
#         fg_color=CARD_COLOR,
#         corner_radius=20
#     )

#     table_container.pack(
        
        
#      fill="both",
#         expand=True,
#         padx=35,
#         pady=20
#     )

#             # =====================================================
#             # HEADER
#             # =====================================================

#     header_frame = ctk.CTkFrame(
#         table_container,
#         fg_color=BLUE,
#         corner_radius=12,
#         height=55
#     )

#     header_frame.pack(fill="x", padx=10, pady=(10, 8))
#     header_frame.pack_propagate(False)

#     headers = [
#                 "Person ID",
#                 "Name",
#                 "Age",
#                 "Gender",
#                 "Location",
#                 "Status",
#                 "Contact"
#             ]

#     widths = [90, 140, 60, 80, 140, 100, 120]

#     for header, width in zip(headers, widths):

#                 lbl = ctk.CTkLabel(
#                     header_frame,
#                     text=header,
#                     width=width,
#                     font=("Segoe UI", 14, "bold"),
#                     text_color="white"
#                 )

#                 lbl.pack(side="left", padx=5, pady=15)

#             # =====================================================
#             # RECORDS
#             # =====================================================

#     records = [

#                 ("MP101", "Rahul Sharma", "14", "Male", "Delhi", "Missing", "9876543210"),

#                 ("MP102", "Anjali Verma", "11", "Female", "Mumbai", "Found", "9123456780"),

#                 ("MP103", "Aman Khan", "17", "Male", "Lucknow", "Searching", "9988776655"),

#                 ("MP104", "Priya Singh", "9", "Female", "Patna", "Missing", "9011223344"),

#                 ("MP105", "Arjun Mehta", "13", "Male", "Jaipur", "Found", "9090909090")
#             ]

#             # =====================================================
#             # ROWS
#             # =====================================================

#     for index, record in enumerate(records):

#                 if index % 2 == 0:
#                     row_color = "#334155"
#                 else:
#                     row_color = "#1e293b"

#                 row_frame = ctk.CTkFrame(
#                     table_container,
#                     fg_color=row_color,
#                     corner_radius=12,
#                     height=60,
#                     border_width=1,
#                     border_color="#475569"
#                 )

#                 row_frame.pack(fill="x", padx=10, pady=5)
#                 row_frame.pack_propagate(False)

#                 for i, (value, width) in enumerate(zip(record, widths)):

#                     text_color = "white"

#                     if i == 5:

#                         if value == "Found":
#                             text_color = "#22c55e"

#                         elif value == "Missing":
#                             text_color = "#ef4444"

#                         elif value == "Searching":
#                             text_color = "#f59e0b"

#                     value_label = ctk.CTkLabel(
#                         row_frame,
#                         text=value,
#                         width=width,
#                         font=("Segoe UI", 13),
#                         text_color=text_color
#                     )

#                     value_label.pack(side="left", padx=5, pady=18)

#             # =====================================================
#             # FOOTER
#             # =====================================================
            
            
#     content_frame.bind(
#         "<Button-1>",
#         lambda event: content_frame.focus_set()
#     )


#     footer_frame = ctk.CTkFrame(
#                 table_container,
#                 fg_color="#334155",
#                 corner_radius=12,
#                 height=60
#             )

#     footer_frame.pack(fill="x", padx=10, pady=(20, 15))
#     footer_frame.pack_propagate(False)

#     total_label = ctk.CTkLabel(
#                 footer_frame,
#                 text=f"📄 Total Records Found : {len(records)}",
#                 font=("Segoe UI", 16, "bold"),
#                 text_color="#38bdf8"
#             )

#     total_label.place(relx=0.03, rely=0.5, anchor="w")

#     export_btn = ctk.CTkButton(
#                 footer_frame,
#                 text="⬇ Export Report",
#                 width=170,
#                 height=40,
#                 fg_color=BLUE,
#                 hover_color=BLUE_HOVER
#             )

#     export_btn.place(relx=0.97, rely=0.5, anchor="e")

#     return 



        
import customtkinter as ctk
import pyodbc

from tkinter import messagebox
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

from components.config import *


def view_all_record(content_frame):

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
        text="All Missing Person Records",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )
    title.pack(anchor="w", padx=40, pady=(35, 8))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Manage and monitor all registered missing person data",
        font=("Segoe UI", 18),
        text_color=SUBTEXT
    )
    subtitle.pack(anchor="w", padx=40)

    # =====================================================
    # SEARCH FUNCTION
    # =====================================================

    def search_record():

        search_value = search_entry.get()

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
            last_seen_location,
            contact_number
        FROM missing_persons
        WHERE
            full_name LIKE ?
            OR CAST(id AS VARCHAR) LIKE ?
        """, (
            f'%{search_value}%',
            f'%{search_value}%'
        ))

        result = cursor.fetchall()

        conn.close()

        if result:

            messagebox.showinfo(
                "Search Result",
                f"{len(result)} Record Found"
            )

        else:

            messagebox.showwarning(
                "Not Found",
                "No Record Found"
            )

    # =====================================================
    # EXPORT PDF FUNCTION
    # =====================================================

    def export_pdf():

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
            last_seen_location,
            contact_number
        FROM missing_persons
        """)

        rows = cursor.fetchall()

        conn.close()

        pdf = canvas.Canvas(
            "Missing_Person_Report.pdf",
            pagesize=letter
        )

        pdf.setFont("Helvetica-Bold", 18)

        pdf.drawString(
            180,
            770,
            "Missing Person Report"
        )

        y = 730

        pdf.setFont("Helvetica", 11)

        for row in rows:

            line = (
                f"ID: {row.id} | "
                f"Name: {row.full_name} | "
                f"Age: {row.age} | "
                f"Gender: {row.gender} | "
                f"Location: {row.last_seen_location} | "
                f"Contact: {row.contact_number}"
            )

            pdf.drawString(40, y, line)

            y -= 25

            if y < 50:

                pdf.showPage()

                y = 750

        pdf.save()

        messagebox.showinfo(
            "Export Success",
            "PDF Exported Successfully"
        )

    # =====================================================
    # TOP BAR
    # =====================================================

    top_bar = ctk.CTkFrame(
        content_frame,
        fg_color="transparent"
    )
    top_bar.pack(fill="x", padx=35, pady=(20, 10))

    search_entry = ctk.CTkEntry(
        top_bar,
        width=320,
        height=45,
        placeholder_text="Search by Name or ID",
        corner_radius=12
    )
    search_entry.pack(side="left")

    search_btn = ctk.CTkButton(
        top_bar,
        text="🔍 Search",
        width=130,
        height=45,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        command=search_record
    )
    search_btn.pack(side="left", padx=10)

    refresh_btn = ctk.CTkButton(
        top_bar,
        text="⟳ Refresh",
        width=130,
        height=45,
        fg_color="#334155",
        hover_color="#475569",
        command=lambda: view_all_record(content_frame)
    )
    refresh_btn.pack(side="right")

    # =====================================================
    # TABLE CONTAINER
    # =====================================================

    table_container = ctk.CTkScrollableFrame(
        content_frame,
        fg_color=CARD_COLOR,
        corner_radius=20
    )

    table_container.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=20
    )

    # =====================================================
    # HEADER
    # =====================================================

    header_frame = ctk.CTkFrame(
        table_container,
        fg_color=BLUE,
        corner_radius=12,
        height=55
    )

    header_frame.pack(fill="x", padx=10, pady=(10, 8))
    header_frame.pack_propagate(False)

    headers = [
        "Person ID",
        "Name",
        "Age",
        "Gender",
        "Location",
        "Status",
        "Contact"
    ]

    widths = [90, 140, 60, 80, 140, 100, 120]

    for header, width in zip(headers, widths):

        lbl = ctk.CTkLabel(
            header_frame,
            text=header,
            width=width,
            font=("Segoe UI", 14, "bold"),
            text_color="white"
        )

        lbl.pack(side="left", padx=5, pady=15)

    # =====================================================
    # DATABASE CONNECTION
    # =====================================================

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
    """)

    data = cursor.fetchall()

    records = []

    for row in data:

        records.append(

            (
                 f"MP{100 + row.id}",
                 row.full_name,
                 str(row.age),
                 row.gender,
                 row.location,
                 row.status,
                 row.contact
            )
        )

    conn.close()

    # =====================================================
    # ROWS
    # =====================================================

    for index, record in enumerate(records):

        if index % 2 == 0:
            row_color = "#334155"
        else:
            row_color = "#1e293b"

        row_frame = ctk.CTkFrame(
            table_container,
            fg_color=row_color,
            corner_radius=12,
            height=60,
            border_width=1,
            border_color="#475569"
        )

        row_frame.pack(fill="x", padx=10, pady=5)
        row_frame.pack_propagate(False)

        for i, (value, width) in enumerate(zip(record, widths)):

            text_color = "white"

            if i == 5:

                if value == "Found":
                    text_color = "#22c55e"

                elif value == "Missing":
                    text_color = "#ef4444"

                elif value == "Searching":
                    text_color = "#f59e0b"

            value_label = ctk.CTkLabel(
                row_frame,
                text=value,
                width=width,
                font=("Segoe UI", 13),
                text_color=text_color
            )

            value_label.pack(side="left", padx=5, pady=18)

    # =====================================================
    # FOOTER
    # =====================================================

    content_frame.bind(
        "<Button-1>",
        lambda event: content_frame.focus_set()
    )

    footer_frame = ctk.CTkFrame(
        table_container,
        fg_color="#334155",
        corner_radius=12,
        height=60
    )

    footer_frame.pack(fill="x", padx=10, pady=(20, 15))
    footer_frame.pack_propagate(False)

    total_label = ctk.CTkLabel(
        footer_frame,
        text=f"📄 Total Records Found : {len(records)}",
        font=("Segoe UI", 16, "bold"),
        text_color="#38bdf8"
    )

    total_label.place(relx=0.03, rely=0.5, anchor="w")

    export_btn = ctk.CTkButton(
        footer_frame,
        text="⬇ Export Report",
        width=170,
        height=40,
        fg_color=BLUE,
        hover_color=BLUE_HOVER,
        command=export_pdf
    )

    export_btn.place(relx=0.97, rely=0.5, anchor="e")

    return