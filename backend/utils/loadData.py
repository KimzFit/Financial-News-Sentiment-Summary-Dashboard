import pandas as pd
from pathlib import Path

def get_financial_news(filename="Financial.csv"):
    """
    อ่านไฟล์ CSV และ Return เป็น List ของ Dictionary (ไม่เอา Index)
    """
    # 1. ชี้ Path ไปที่ไฟล์
    current_dir = Path(__file__).resolve().parent
    csv_path = current_dir.parent / "data" / filename
    
    try:
        # 2. อ่านไฟล์ด้วย Pandas
        df = pd.read_csv(csv_path, encoding='utf-8')
        
        # 3. แปลงเป็น List ของ Dictionary (ตรงนี้แหละครับที่ตัด Index ออกให้เลย)
        # orient='records' หมายถึงให้จัดรูปแบบเป็น [{column: value}, {column: value}]
        data_list = df.to_dict(orient='records')
        
        return data_list

    except FileNotFoundError:
        print(f"หาไฟล์ไม่เจอครับ: {csv_path}")
        return []
    except Exception as e:
        print(f"เกิดข้อผิดพลาด: {e}")
        return []


