from anthropic import Anthropic
from dotenv import load_dotenv
import os

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def build_prompt(question, retrieved_results):
    """ประกอบ context ที่ retrieve มา + คำถาม ให้เป็น prompt เดียว"""
    context = "\n".join(r["text"] for r in retrieved_results)

    prompt = f"""You are a nutrition assistant. Answer only using the data provided below.
If the requested information is not in the data, respond with "Sorry, this information is not in the database." Do not guess or use outside knowledge.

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