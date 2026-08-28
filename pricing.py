PRICE_PER_MILLION_INPUT = 1.00   # USD
PRICE_PER_MILLION_OUTPUT = 5.00  # USD
USD_TO_THB = 36  # ปรับตามอัตราแลกเปลี่ยนปัจจุบัน

def calcualte_cost(usage):
    input_cost = (usage["input_tokens"] / 1_000_000) * PRICE_PER_MILLION_INPUT
    output_cost = (usage["output_tokens"] / 1_000_000) * PRICE_PER_MILLION_OUTPUT
    total_usd = input_cost + output_cost
    total_thb = total_usd * USD_TO_THB
    return {
        "input_tokens": usage["input_tokens"],
        "output_tokens": usage["output_tokens"],
        "total_tokens": usage["input_tokens"] + usage["output_tokens"],
        "cost_usd": total_usd,
        "cost_thb": total_thb
    }