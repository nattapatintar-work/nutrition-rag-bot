test_cases = [
    # มีคำตอบแน่นอน (ต้อง retrieve เจอ + ตอบมีตัวเลข)
    {"question": "How much protein is in cornstarch?", "type": "has_answer", "expect_keyword": "cornstarch"},
    {"question": "How many calories are in pecans?", "type": "has_answer", "expect_keyword": "pecan"},
    {"question": "What is the fat content of raw eggplant?", "type": "has_answer", "expect_keyword": "eggplant"},
    {"question": "How much carbohydrate is in uncooked teff?", "type": "has_answer", "expect_keyword": "teff"},
    {"question": "How much protein is in grilled chicken?", "type": "has_answer", "expect_keyword": "chicken"},

    # ไม่มีในฐานข้อมูล (ต้องปฏิเสธ ไม่เดามั่ว)
    {"question": "How much protein is in pad thai?", "type": "no_answer"},
    {"question": "How many calories are in tom yum soup?", "type": "no_answer"},
    {"question": "What is the fat content of mango sticky rice?", "type": "no_answer"},

    # คำถามกำกวม (ไม่ควรมั่วแนะนำอาหารเฉพาะเจาะจง)
    {"question": "hello", "type": "ambiguous"},
    {"question": "what can you help me with?", "type": "ambiguous"},
]

