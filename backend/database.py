from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

# ใช้ SQLite สำหรับทดสอบระบบแบบรวดเร็ว (ไฟล์ชื่อ news_data.db จะถูกสร้างขึ้นมา)
DATABASE_URL = "sqlite:///news_data.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ออกแบบ Schema ของตาราง
class FinancialNews(Base):
    __tablename__ = "financial_news"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    url = Column(String(500), unique=True, nullable=False) # ป้องกันข่าวซ้ำ
    published_at = Column(DateTime, default=datetime.datetime.utcnow)
    category = Column(String(50))
    content = Column(Text, nullable=True)
    
    # คอลัมน์ด้านล่างนี้ ปล่อยว่างไว้ก่อน รอเติมข้อมูลตอนทำ Phase 2 (NLP)
    summary = Column(Text, nullable=True)
    sentiment_label = Column(String(20), nullable=True)
    sentiment_score = Column(Float, nullable=True)

# คำสั่งสร้างตาราง
Base.metadata.create_all(bind=engine)


