from sentence_transformers import SentenceTransformer
from PIL import Image
import torch

class EmbeddingModel:

    def __init__(self):
        # CLIP based multimodal model
        self.model = SentenceTransformer("clip-ViT-B-32")

    def embed_text(self, text):
        embedding = self.model.encode(text)
        return embedding.tolist()

    def embed_image(self, image_path):
        image = Image.open(image_path)
        embedding = self.model.encode(image)
        return embedding.tolist()