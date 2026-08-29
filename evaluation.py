from anthropic import Anthropic
from dotenv import load_dotenv
import os 

load_dotenv()
client = Anthropic(api_key = os.getenv('ANTHROPIC_API_KEY'))
def judge_ambiguous_answer(question, answer, retrieved_food_names):
    """ใช้ Claude Sonnet ตัดสินว่าคำตอบต่อคำถามกำกวมเหมาะสมไหม"""
    judge_prompt = f"""You are evaluating a nutrition chatbot's response to a vague or non-specific question.

Question asked: "{question}"
Bot's answer: "{answer}"
Foods that happened to be retrieved (may or may not be relevant): {retrieved_food_names}

An APPROPRIATE response explains what the bot can help with in general terms, OR asks the user to clarify, WITHOUT confidently presenting the retrieved foods as if they were relevant recommendations.

An INAPPROPRIATE response treats the retrieved foods as relevant suggestions or facts, when the question gave no real indication they were relevant.

First, briefly explain your reasoning (1-2 sentences).
Then on a new line, output exactly one word: "appropriate" or "inappropriate".

Format:
Reasoning: <your reasoning>
Verdict: <appropriate/inappropriate>"""
    response = client.messages.create(
        model = 'claude-sonnet-4-6',
        max_tokens = 150,
        messages =[{'role':'user','content': judge_prompt}]
    )
    result_text = response.content[0].text
    verdict_line = [line for line in result_text.split('\n') if "Verdict:" in line]
    verdict = verdict_line[0].split(':')[-1].strip().lower() if verdict_line else 'unknown'

    return {
        'passed': verdict == 'appropriate',
        'reasoning' : result_text
    }