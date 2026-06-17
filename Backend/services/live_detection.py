import cv2
import face_recognition

from Backend.services.camera_handler import CameraHandler
from Backend.services.face_matcher import search_face
from Backend.services.alert_system import play_alert

def start_live_detection():

    camera = CameraHandler()

    already_alerted = set()

    while True:

        frame = camera.get_frame()

        if frame is None:
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        rgb_frame = rgb_frame.astype('uint8')

        face_locations = face_recognition.face_locations(rgb_frame)

        face_encodings = face_recognition.face_encodings(
            rgb_frame,
            face_locations
        )

        for face_encoding, face_location in zip(
            face_encodings,
            face_locations
        ):

            result = search_face(face_encoding)

            name = "Unknown"

            if result["found"]:

                name = result["name"]

                if name not in already_alerted:

                    play_alert()

                    print(f"ALERT: Missing Person Found -> {name}")

                    already_alerted.add(name)

            top, right, bottom, left = face_location

            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                name,
                (left, top - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )

        cv2.imshow("Missing Person Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()