from anthropic import Anthropic
from dotenv import load_dotenv
import os

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def build_prompt(question, retrieved_results):
    context = "\n".join(r["text"] for r in retrieved_results)

    prompt = f"""You are a nutrition assistant. Follow these rules strictly:

1. Only answer using the data provided below.
2. If the question asks about a specific food that is not in the data, respond with "Sorry, this information is not in the database."
3. If the question is a greeting, small talk, or not a specific nutrition question (e.g. "hello", "what can you help with"), respond with a short friendly message explaining you can answer nutrition questions about foods in the database. Do NOT list or suggest specific foods from the data below in this case, since they were only retrieved by coincidence and may not be relevant.
4. Never guess or use outside knowledge beyond the data provided.

Data:
{context}

Question: {question}"""

    return prompt


def generate_answer(question, retrieved_results):
    """
    สร้างคำตอบจากคำถาม + ข้อมูลที่ retrieve มา โดยเรียก Claude API

    Args:
        question: คำถามของ user (string)
        retrieved_results: list ของ dict ที่ได้จาก retrieve() (มี text, name, vector)

    Returns:
        คำตอบเป็น string
    """
    prompt = build_prompt(question, retrieved_results)

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    answer = response.content[0].text
    usage = {
        'input_tokens' : response.usage.input_tokens,
        'output_tokens' : response.usage.output_tokens  
    }
    return answer , usage