import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from utils import load_pdf, chunk_text

model = SentenceTransformer('all-MiniLM-L6-v2')


class RAG:
    def __init__(self, file_path):
        text = load_pdf(file_path)
        self.chunks = chunk_text(text)

        self.embeddings = model.encode(self.chunks)

        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(self.embeddings))

    def search(self, query, k=3):
        query_vec = model.encode([query])
        distances, indices = self.index.search(query_vec, k)

        return [self.chunks[i] for i in indices[0]]

    def ask(self, query):
        results = self.search(query)
        context = " ".join(results)
        return f"Answer based on document:\n\n{context}"