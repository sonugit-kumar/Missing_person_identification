import cv2
import face_recognition
import numpy as np

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:

    ret, frame = cap.read()

    if not ret:
        continue

    try:

        print("dtype:", frame.dtype)
        print("shape:", frame.shape)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        rgb = np.ascontiguousarray(
            rgb,
            dtype=np.uint8
        )

        print("rgb dtype:", rgb.dtype)
        print("rgb shape:", rgb.shape)

        faces = face_recognition.face_locations(rgb)

        print("Faces:", faces)

    except Exception as e:

        print("ERROR:", e)

    cv2.imshow("Camera Test", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()