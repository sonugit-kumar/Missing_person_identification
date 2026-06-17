# import customtkinter as ctk

# from components.config import *


# def contact_admin_page(content_frame):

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
#         text="Contact Admin",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#     )
    
#     content_frame.bind(
#         "<Button-1>",
#         lambda event: content_frame.focus_set()
#     )


#     title.pack(anchor="w", padx=40, pady=(30, 5))

#     subtitle = ctk.CTkLabel(
#         content_frame,
#         text="Send message or issue directly to administrator",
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
#     # ENTRY FIELDS
#     # =====================================================

#     fields = [

#         "Your Name",
#         "Email Address",
#         "Phone Number",
#         "Subject"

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
#     # MESSAGE LABEL
#     # =====================================================

#     message_label = ctk.CTkLabel(
#         main_frame,
#         text="Message",
#         font=("Segoe UI", 18, "bold")
#     )

#     message_label.pack(anchor="w", padx=30, pady=(20, 10))

#     # =====================================================
#     # MESSAGE BOX
#     # =====================================================

#     message_box = ctk.CTkTextbox(
#         main_frame,
#         width=700,
#         height=150,
#         corner_radius=12,
#         font=("Segoe UI", 14)
#     )

#     message_box.pack(pady=10)

#     message_box.insert(
#         "0.0",
#         "Write your message here..."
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
#     # SEND BUTTON
#     # =====================================================

#     send_btn = ctk.CTkButton(
#         btn_frame,
#         text="Send Message",
#         width=220,
#         height=50,
#         fg_color="#2563eb",
#         hover_color="#1d4ed8",
#         corner_radius=12,
#         font=("Segoe UI", 15, "bold")
#     )

#     send_btn.pack(side="left", padx=10)

#     # =====================================================
#     # CLEAR BUTTON
#     # =====================================================

#     clear_btn = ctk.CTkButton(
#         btn_frame,
#         text="Clear",
#         width=220,
#         height=50,
#         fg_color="#dc2626",
#         hover_color="#b91c1c",
#         corner_radius=12,
#         font=("Segoe UI", 15, "bold")
#     )

#     clear_btn.pack(side="left", padx=10)


import customtkinter as ctk

from components.config import *


def contact_admin_page(content_frame):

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
        text="Contact Admin",
        font=("Segoe UI", 34, "bold"),
        text_color=TEXT
    )

    title.pack(anchor="w", padx=40, pady=(30, 5))

    subtitle = ctk.CTkLabel(
        content_frame,
        text="Send message or issue directly to administrator",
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
    # ENTRY FIELDS
    # =====================================================

    fields = [

        "Your Name",
        "Email Address",
        "Phone Number",
        "Subject"

    ]

    for field in fields:

        entry = ctk.CTkEntry(
            main_frame,
            width=550,
            height=50,
            placeholder_text=field,
            corner_radius=12,
            font=("Segoe UI", 15)
        )

        entry.pack(pady=12)

    # =====================================================
    # MESSAGE LABEL
    # =====================================================

    message_label = ctk.CTkLabel(
        main_frame,
        text="Message",
        font=("Segoe UI", 18, "bold")
    )

    message_label.pack(anchor="w", padx=30, pady=(20, 10))

    # =====================================================
    # MESSAGE BOX
    # =====================================================

    message_box = ctk.CTkTextbox(
        main_frame,
        width=700,
        height=150,
        corner_radius=12,
        font=("Segoe UI", 14)
    )

    message_box.pack(pady=10)

    message_box.insert(
        "0.0",
        "Write your message here..."
    )

    # =====================================================
    # CLICK OUTSIDE = REMOVE CURSOR
    # =====================================================

    def remove_focus(event):

        widget = event.widget

        if not isinstance(widget, (ctk.CTkEntry, ctk.CTkTextbox)):
            content_frame.focus_set()

    content_frame.bind("<Button-1>", remove_focus)
    main_frame.bind("<Button-1>", remove_focus)

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    btn_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    btn_frame.pack(pady=30)

    # =====================================================
    # SEND BUTTON
    # =====================================================

    send_btn = ctk.CTkButton(
        btn_frame,
        text="Send Message",
        width=220,
        height=50,
        fg_color="#2563eb",
        hover_color="#1d4ed8",
        corner_radius=12,
        font=("Segoe UI", 15, "bold")
    )

    send_btn.pack(side="left", padx=10)

    # =====================================================
    # CLEAR BUTTON
    # =====================================================

    clear_btn = ctk.CTkButton(
        btn_frame,
        text="Clear",
        width=220,
        height=50,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        corner_radius=12,
        font=("Segoe UI", 15, "bold")
    )

    clear_btn.pack(side="left", padx=10)