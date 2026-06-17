from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

client = QdrantClient(path="./qdrant_data")

client.recreate_collection(
    collection_name="missing_persons",
    vectors_config=VectorParams(
        size=128,
        distance=Distance.COSINE
    )
)

print("Qdrant Collection Created")