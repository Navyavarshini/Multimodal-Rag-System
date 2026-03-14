import chromadb
from src.embeddings.model_loader import EmbeddingModel


class ChromaManager:

    def __init__(self):

        self.client = chromadb.PersistentClient(path="./chroma_db")

        try:
            self.collection = self.client.get_collection("documents")
        except:
            self.collection = self.client.create_collection("documents")

        self.model = EmbeddingModel()

    def index_documents(self, data):

        for i, item in enumerate(data):

            if item["content_type"] == "image":
                embedding = self.model.embed_image(item["content"])
            else:
                embedding = self.model.embed_text(item["content"])

            self.collection.add(
                embeddings=[embedding],
                documents=[item["content"]],
                metadatas=[{
                    "document_id": item["document_id"],
                    "page_number": item["page_number"],
                    "content_type": item["content_type"]
                }],
                ids=[f"doc_{i}"]
            )