import face_recognition
import os
import pickle

IMAGE_FOLDER = "backend/images"

known_encodings = []
known_names = []

for file_name in os.listdir(IMAGE_FOLDER):

    image_path = os.path.join(IMAGE_FOLDER, file_name)

    print(f"Processing: {file_name}")

    try:

        # ==============================
        # LOAD IMAGE
        # ==============================

        image = face_recognition.load_image_file(image_path)

        # ==============================
        # ENCODE FACE
        # ==============================

        face_encodings = face_recognition.face_encodings(image)

        if len(face_encodings) > 0:

            known_encodings.append(face_encodings[0])

            name = os.path.splitext(file_name)[0]

            known_names.append(name)

            print(f"{name} encoded successfully")

        else:

            print("No face found")

    except Exception as e:

        print("Error:", e)

# ==============================
# SAVE ENCODINGS
# ==============================

data = {
    "encodings": known_encodings,
    "names": known_names
}

with open("encodings.pkl", "wb") as f:
    pickle.dump(data, f)

print("\nencodings.pkl created successfully")