from embedding import build_database
from retrieval  import retrieve
from generation import generate_answer
import pandas as pd

df_clean = pd.read_csv("data/nutrition_clean.csv")
database = build_database(df_clean)

question = "chicken protein"
results = retrieve(question, database, k=3)
answer = generate_answer(question, results)
print(answer)
