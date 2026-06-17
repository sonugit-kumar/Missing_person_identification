import os
import face_recognition

from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

client = QdrantClient(path="./qdrant_data")

dataset_path = "backend/dataset"

person_id = 1

for file_name in os.listdir(dataset_path):

    image_path = os.path.join(dataset_path, file_name)

    image = face_recognition.load_image_file(image_path)

    encodings = face_recognition.face_encodings(image)

    if len(encodings) > 0:

        embedding = encodings[0]

        name = os.path.splitext(file_name)[0]

        client.upsert(
            collection_name="missing_persons",
            points=[
                PointStruct(
                    id=person_id,
                    vector=embedding.tolist(),
                    payload={
                        "name": name
                    }
                )
            ]
        )

        print(f"{name} Added")

        person_id += 1

    else:
        print(f"No Face Found: {file_name}")