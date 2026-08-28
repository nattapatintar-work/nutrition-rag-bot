import pickle
import os 
from embedding import build_database

def load_or_build_database(df_clean, path = 'data/database.pkl'):
    """
    โหลด database จากไฟล์ .pkl ถ้ามีอยู่แล้ว
    ถ้ายังไม่มี ให้สร้างใหม่ (embed) แล้วเซฟไว้เผื่อใช้รอบหน้า
    """
    if os.path.exists(path):
        with open(path,'rb') as f:
            return pickle.load(f)
    else:
        database = build_database(df_clean)
        with open(path,'wb') as f:
            pickle.dump(database ,f)
        return database 
