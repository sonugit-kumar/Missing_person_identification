import face_recognition
import numpy as np
from PIL import Image


known_face_encodings = []
known_face_names = []


# ==========================================
# LOAD TEST IMAGE
# ==========================================

try:

    # force RGB
    pil_image = Image.open(
        "Backend/database/sonu.jpg"
    ).convert("RGB")

    image = np.array(pil_image)

    encodings = face_recognition.face_encodings(
        image
    )

    if len(encodings) > 0:

        encoding = encodings[0]

        known_face_encodings.append(encoding)

        known_face_names.append("Sonu")

        print("KNOWN FACE LOADED")

    else:

        print("NO FACE FOUND IN IMAGE")

except Exception as e:

    print("IMAGE ERROR:", e)


# ==========================================
# SEARCH FACE
# ==========================================

def search_face(face_encoding):

    matches = face_recognition.compare_faces(
        known_face_encodings,
        face_encoding
    )

    face_distances = face_recognition.face_distance(
        known_face_encodings,
        face_encoding
    )

    if len(face_distances) > 0:

        best_match_index = np.argmin(
            face_distances
        )

        if matches[best_match_index]:

            return {
                "found": True,
                "name": known_face_names[best_match_index]
            }

    return {
        "found": False,
        "name": "Unknown"
    }