# embedding.py
import pandas as pd
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def make_text_short(row):
    return f"{row['name']} calories {row['calories']} protein {row['protein']} fat {row['total_fat']} carb {row['carbohydrate']}"

def build_database(df):
    df["text_short"] = df.apply(make_text_short, axis=1)
    embeddings = model.encode(df["text_short"].tolist(), show_progress_bar=True)
    
    database = []
    for i in range(len(df)):
        database.append({
            "text": df["text_short"].iloc[i],
            "name": df["name"].iloc[i],
            "vector": embeddings[i]
        })
    return database