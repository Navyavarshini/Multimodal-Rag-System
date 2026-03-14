from src.vector_store.chroma_manager import ChromaManager


class Retriever:

    def __init__(self):

        self.manager = ChromaManager()

    def retrieve(self, query, top_k=5):

        query_embedding = self.manager.model.embed_text(query)

        results = self.manager.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k * 10   # retrieve more candidates
        )

        items = []

        for doc, meta in zip(results["documents"][0], results["metadatas"][0]):

            items.append({
                "content": doc,
                "document_id": meta["document_id"],
                "page_number": meta["page_number"],
                "content_type": meta["content_type"]
            })

        # ---------- Fusion Strategy ----------

        texts = [i for i in items if i["content_type"] == "text"]
        images = [i for i in items if i["content_type"] == "image"]
        tables = [i for i in items if i["content_type"] == "table"]

        fused = []

        # Ensure at least one of each modality if available
        if texts:
            fused.append(texts[0])

        if images:
            fused.append(images[0])

        if tables:
            fused.append(tables[0])

        # Add remaining results
        remaining = texts[1:] + images[1:] + tables[1:]

        fused.extend(remaining)

        return fused[:top_k]