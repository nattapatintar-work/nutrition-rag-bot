import pandas as pd 
from database_loader import load_or_build_database
from retrieval import retrieve
from generation import generate_answer
from test_questions import test_cases
from evaluation import judge_ambiguous_answer


df_clean  = pd.read_csv('data/nutrition_clean.csv')
database = load_or_build_database(df_clean)

print(f"{'STATUS':<8} {'TYPE':<12} QUESTION")
print("-" * 70)

for tc in test_cases:
    question = tc['question']
    results = retrieve(question, database, k=3)
    answer , usage = generate_answer(question, results)
    if tc['type'] == 'has_answer':
        passed = tc['expect_keyword'].lower() in answer.lower()
    elif tc['type'] == 'no_answer':
        passed = 'not in the database' in answer.lower()
    elif tc['type'] == 'ambiguous':
        retrieved_food_names = [r['name'] for r in results]
        judge_result = judge_ambiguous_answer(question, answer, retrieved_food_names)
        passed = judge_result["passed"]

    status = 'Pass' if passed else 'Fail'
    print(f"{status:<8} {tc['type']:<12} {question}")
    # Value ค่าที่จะ print (เช่น 'STATUS') , < — จัดชิดซ้าย (left-align)  , width — ความกว้างขั้นต่ำที่ต้องการ (หน่วยเป็นตัวอักษร) ถ้าข้อความสั้นกว่านี้ จะเติมช่องว่างด้านขวาให้ครบ
    '''print(f"{'STATUS':<8}|")
    # STATUS  | กำหนด width ไว้ที่ 8 → เติมช่องว่าง 2 ช่องด้านขวาให้ครบ 8 ตัวอักษร
    '''
    if not passed:
        print(f'->       got {answer[:150]}')
        if tc['type'] == 'ambiguous':
            print(f'       judge reasoning: {judge_result['reasoning']}')
    
