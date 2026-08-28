from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(question, database, k=3):
    """
    หาข้อมูล k แถวที่ใกล้เคียงกับคำถามมากที่สุดจาก database

    Args:
        question: คำถามของ user (string)
        database: list ของ dict ที่มี text, name, vector
        k: จำนวนแถวที่อยากดึงมา (default=3)

    Returns:
        list ของ dict ที่ใกล้เคียงที่สุด เรียงจากมากไปน้อย
    """
    q_vec = model.encode(question)
    all_vectors = np.array([d["vector"] for d in database])
    sims = cosine_similarity([q_vec], all_vectors)[0]
    top_k_idx = sims.argsort()[-k:][::-1]
    return [database[i] for i in top_k_idx]