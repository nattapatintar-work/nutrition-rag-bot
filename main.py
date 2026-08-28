# main.py
import pandas as pd
from database_loader import load_or_build_database   # เปลี่ยนตรงนี้
from retrieval import retrieve
from generation import generate_answer
from pricing import calculate_cost

df_clean = pd.read_csv("data/nutrition_clean.csv")
database = load_or_build_database(df_clean)            # เปลี่ยนตรงนี้ (จากเดิมที่เรียก build_database(df_clean) ตรงๆ)

question = "chicken protein"
results = retrieve(question, database, k=3)
answer , usage = generate_answer(question, results)
cost = calculate_cost(usage)

print(answer)
print(f"\n--- Token Usage ---")
print(f"Input tokens: {cost['input_tokens']}")
print(f"Output tokens: {cost['output_tokens']}")
print(f"Total tokens: {cost['total_tokens']}")
print(f'Cost: ${cost['cost_usd']:.6f} USD ({cost['cost_thb']:.4f} บาท)')