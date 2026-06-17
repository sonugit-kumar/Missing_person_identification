# import customtkinter as ctk
# import cv2

# from PIL import Image, ImageTk
# from components.config import *


# def start_face_recognition(content_frame):

#     # =====================================================
#     # CLEAR OLD CONTENT
#     # =====================================================

#     for widget in content_frame.winfo_children():
#         widget.destroy()

#     # =====================================================
#     # TITLE
#     # =====================================================

#     title = ctk.CTkLabel(
#         content_frame,
#         text="Start face recognition",
#         font=("Segoe UI", 34, "bold"),
#         text_color=TEXT
#     )
#     title.pack(anchor="w", padx=40, pady=(30, 10))

#     # =====================================================
#     # MAIN CAMERA FRAME
#     # =====================================================

#     camera_frame = ctk.CTkFrame(
#         content_frame,
#         fg_color=CARD_COLOR,
#         corner_radius=20
#     )

#     camera_frame.pack(
#         fill="both",
#         expand=True,
#         padx=40,
#         pady=20
#     )

#     # =====================================================
#     # CAMERA DISPLAY
#     # =====================================================

#     camera_label = ctk.CTkLabel(
#         camera_frame,
#         text="📷 Camera is Off",
#         width=850,
#         height=400,
#         fg_color="#0f172a",
#         corner_radius=20,
#         font=("Segoe UI", 28, "bold"),
#         text_color="white"
#     )

#     camera_label.pack(pady=(25, 20))

#     # =====================================================
#     # VARIABLES
#     # =====================================================

#     cap = None
#     running = False

#     # =====================================================
#     # UPDATE CAMERA FRAME
#     # =====================================================

#     def update_frame():

#         nonlocal cap
#         nonlocal running

#         if running and cap is not None:

#             ret, frame = cap.read()

#             if ret:

#                 # Convert BGR to RGB
#                 frame = cv2.cvtColor(
#                     frame,
#                     cv2.COLOR_BGR2RGB
#                 )

#                 # Resize Frame
#                 frame = cv2.resize(
#                     frame,
#                     (850, 400)
#                 )

#                 # Convert to PIL Image
#                 img = Image.fromarray(frame)

#                 # Convert to Tkinter Image
#                 imgtk = ImageTk.PhotoImage(image=img)

#                 # Show Image
#                 camera_label.imgtk = imgtk

#                 camera_label.configure(
#                     image=imgtk,
#                     text=""
#                 )

#             # Repeat Function
#             camera_label.after(10, update_frame)

#     # =====================================================
#     # START CAMERA
#     # =====================================================

#     def start_camera():

#         nonlocal cap
#         nonlocal running

#         if not running:

#             cap = cv2.VideoCapture(0)

#             if not cap.isOpened():
#                 print("Camera not found")
#                 return

#             running = True

#             update_frame()

#     # =====================================================
#     # STOP CAMERA
#     # =====================================================

#     def stop_camera():

#         nonlocal cap
#         nonlocal running

#         running = False

#         if cap is not None:

#             cap.release()
#             cap = None

#         camera_label.configure(
#             image="",
#             text="📷 Camera is Off"
#         )

#     # =====================================================
#     # BUTTON FRAME
#     # =====================================================

#     btn_frame = ctk.CTkFrame(
#         camera_frame,
#         fg_color="transparent"
#     )

#     btn_frame.pack(pady=(10, 30))

#     # =====================================================
#     # START BUTTON
#     # =====================================================

#     start_btn = ctk.CTkButton(
#         btn_frame,
#         text="▶ Start Camera",
#         width=220,
#         height=55,
#         corner_radius=12,
#         font=("Segoe UI", 16, "bold"),
#         fg_color="#16a34a",
#         hover_color="#15803d",
#         command=start_camera
#     )

#     start_btn.pack(
#         side="left",
#         padx=20
#     )

#     # =====================================================
#     # STOP BUTTON
#     # =====================================================

#     stop_btn = ctk.CTkButton(
#         btn_frame,
#         text="⏹ Stop Camera",
#         width=220,
#         height=55,
#         corner_radius=12,
#         font=("Segoe UI", 16, "bold"),
#         fg_color="#dc2626",
#         hover_color="#b91c1c",
#         command=stop_camera
#     )

#     stop_btn.pack(
#         side="left",
#         padx=20
#     )
    
#     return


import customtkinter as ctk
import cv2
import face_recognition
import pickle
import numpy as np
import threading
import pyodbc
import winsound

from PIL import Image, ImageTk
from tkinter import messagebox


# =========================================================
# START FACE RECOGNITION
# =========================================================

def start_face_recognition(content_frame):

    # =====================================================
    # CLEAR FRAME
    # =====================================================

    for widget in content_frame.winfo_children():
        widget.destroy()

    # =====================================================
    # TITLE
    # =====================================================

    title = ctk.CTkLabel(
        content_frame,
        text="Missing Person Detection",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=20)

    # =====================================================
    # CAMERA LABEL
    # =====================================================

    camera_label = ctk.CTkLabel(
        content_frame,
        text=""
    )
    camera_label.pack(pady=10)

    # =====================================================
    # STATUS LABEL
    # =====================================================

    status_label = ctk.CTkLabel(
        content_frame,
        text="Camera Stopped",
        text_color="red",
        font=("Arial", 18, "bold")
    )
    status_label.pack(pady=10)

    # =====================================================
    # LOAD ENCODINGS
    # =====================================================

    try:

        with open("encodings.pkl", "rb") as file:

            data = pickle.load(file)

        known_face_encodings = data["encodings"]

        known_face_names = data["names"]

    except Exception as e:

        status_label.configure(
            text=f"Encoding Error: {e}",
            text_color="red"
        )

        return

    # =====================================================
    # VARIABLES
    # =====================================================

    running = False

    cap = None

    detected_names = set()

    # =====================================================
    # SAVE NOTIFICATION
    # =====================================================

    def save_notification(name):

        try:

            conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=SONU\MSSQLSERVER01;'
                r'DATABASE=MissingPersonDB;'
                r'Trusted_Connection=yes;'
            )

            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO notifications (
                person_name,
                message,
                location
            )
            VALUES (?, ?, ?)
            """, (

                name,
                f"{name} detected successfully",
                "Camera 1"

            ))

            conn.commit()

            conn.close()

        except Exception as e:

            print("Notification Error:", e)

    # =====================================================
    # START CAMERA
    # =====================================================

    def start_camera():

        nonlocal running
        nonlocal cap

        if running:
            return

        cap = cv2.VideoCapture(
            0,
            cv2.CAP_DSHOW
        )

        if not cap.isOpened():

            status_label.configure(
                text="Cannot Open Camera",
                text_color="red"
            )

            return

        running = True

        status_label.configure(
            text="Camera Running",
            text_color="green"
        )

        threading.Thread(
            target=detect_faces,
            daemon=True
        ).start()

    # =====================================================
    # STOP CAMERA
    # =====================================================

    def stop_camera():

        nonlocal running
        nonlocal cap

        running = False

        if cap:
            cap.release()

        status_label.configure(
            text="Camera Stopped",
            text_color="red"
        )

    # =====================================================
    # DETECT FACES
    # =====================================================

    def detect_faces():

        nonlocal running
        nonlocal cap

        while running:

            try:

                ret, frame = cap.read()

                if not ret or frame is None:
                    continue

                # =========================================
                # RESIZE FRAME
                # =========================================

                frame = cv2.resize(
                    frame,
                    (500, 350)
                )

                # =========================================
                # CONVERT TO RGB
                # =========================================

                rgb_frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                rgb_frame = np.ascontiguousarray(
                    rgb_frame,
                    dtype=np.uint8
                )

                # =========================================
                # SMALL FRAME FOR SPEED
                # =========================================

                small_frame = cv2.resize(
                    rgb_frame,
                    (0, 0),
                    fx=0.25,
                    fy=0.25
                )

                # =========================================
                # FACE DETECTION
                # =========================================

                face_locations = face_recognition.face_locations(
                    small_frame,
                    model="hog"
                )

                face_encodings = face_recognition.face_encodings(
                    small_frame,
                    face_locations
                )

                # =========================================
                # LOOP THROUGH FACES
                # =========================================

                for (
                    top,
                    right,
                    bottom,
                    left
                ), face_encoding in zip(
                    face_locations,
                    face_encodings
                ):

                    # =====================================
                    # SCALE BACK
                    # =====================================

                    top *= 4
                    right *= 4
                    bottom *= 4
                    left *= 4

                    matches = face_recognition.compare_faces(
                        known_face_encodings,
                        face_encoding
                    )

                    name = "Unknown"

                    color = (0, 0, 255)

                    face_distances = face_recognition.face_distance(
                        known_face_encodings,
                        face_encoding
                    )

                    if len(face_distances) > 0:

                        best_match_index = np.argmin(
                            face_distances
                        )

                        # =================================
                        # MATCH FOUND
                        # =================================

                        if matches[best_match_index]:

                            name = known_face_names[
                                best_match_index
                            ]

                            color = (0, 255, 0)

                            # =============================
                            # BEEP SOUND
                            # =============================

                            winsound.Beep(
                                1000,
                                300
                            )

                            # =============================
                            # STATUS UPDATE
                            # =============================

                            status_label.configure(
                                text=f"{name} Detected",
                                text_color="green"
                            )

                            # =============================
                            # POPUP MESSAGE
                            # =============================

                            if name not in detected_names:

                                detected_names.add(name)

                            status_label.configure(
                               text=f"{name} Detected Successfully",
                               text_color="green"
                            )

                                # =========================
                                # SAVE NOTIFICATION
                                # =========================

                            save_notification(name)

                        else:

                            status_label.configure(
                                text="Unknown Person",
                                text_color="red"
                            )

                    # =====================================
                    # DRAW RECTANGLE
                    # =====================================

                    cv2.rectangle(
                        frame,
                        (left, top),
                        (right, bottom),
                        color,
                        3
                    )

                    cv2.putText(
                        frame,
                        name,
                        (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        color,
                        2
                    )

                # =========================================
                # SHOW FRAME
                # =========================================

                rgb = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                img = Image.fromarray(rgb)

                imgtk = ImageTk.PhotoImage(
                    image=img
                )

                camera_label.imgtk = imgtk

                camera_label.configure(
                    image=imgtk
                )

            except Exception as e:

                print(
                    "Detection Error:",
                    e
                )

        if cap:
            cap.release()

    # =====================================================
    # BUTTON FRAME
    # =====================================================

    button_frame = ctk.CTkFrame(
        content_frame,
        fg_color="transparent"
    )
    button_frame.pack(pady=20)

    # =====================================================
    # START BUTTON
    # =====================================================

    start_btn = ctk.CTkButton(
        button_frame,
        text="Start Camera",
        command=start_camera,
        width=180,
        height=45
    )

    start_btn.grid(
        row=0,
        column=0,
        padx=10
    )

    # =====================================================
    # STOP BUTTON
    # =====================================================

    stop_btn = ctk.CTkButton(
        button_frame,
        text="Stop Camera",
        command=stop_camera,
        fg_color="red",
        hover_color="darkred",
        width=180,
        height=45
    )

    stop_btn.grid(
        row=0,
        column=1,
        padx=10
    )