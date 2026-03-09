from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

# Import Database Setup ที่เราทำไว้จาก Phase 1
from database import SessionLocal, FinancialNews

app = FastAPI(title="Financial News Sentiment API")

# --- ตั้งค่า CORS ---
# สำคัญมาก! เพื่ออนุญาตให้ Frontend (เช่น Next.js ที่รันคนละ Port) สามารถเรียก API นี้ได้
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # ในโหมด Production ควรเปลี่ยนเป็น URL ของ Frontend เช่น "http://localhost:3000"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Dependency สำหรับดึง Session ของ Database ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Endpoint 1: ดึงข่าวสารล่าสุดทั้งหมด ---
@app.get("/api/news")
def get_latest_news(limit: int = 10, db: Session = Depends(get_db)):
    """
    ดึงข้อมูลข่าวล่าสุด พร้อมบทสรุปและ Sentiment
    """
    news = db.query(FinancialNews).order_by(FinancialNews.published_at.desc()).limit(limit).all()
    return news

# --- Endpoint 2: ดึงสถิติ Sentiment Trend สำหรับทำกราฟ ---
@app.get("/api/sentiment/trend")
def get_sentiment_trend(db: Session = Depends(get_db)):
    """
    นับจำนวนข่าวแยกตาม Sentiment (Positive, Negative, Neutral) เพื่อนำไปพล็อตเป็นกราฟโดนัทหรือกราฟแท่ง
    """
    # ใช้ func.count() ของ SQLAlchemy เพื่อนับจำนวนแยกตาม Label
    trend_data = (
        db.query(FinancialNews.sentiment_label, func.count(FinancialNews.id).label('count'))
        .group_by(FinancialNews.sentiment_label)
        .all()
    )
    
    # แปลงข้อมูลให้อยู่ในรูปแบบ Dictionary ที่ Frontend นำไปใช้ง่ายๆ
    result = {
        "positive": 0,
        "negative": 0,
        "neutral": 0
    }
    
    for label, count in trend_data:
        if label and label.lower() in result:
            result[label.lower()] = count
            
    return result

# --- Endpoint 3: ค้นหาข่าวแยกตามหมวดหมู่ (Category) ---
@app.get("/api/news/{category}")
def get_news_by_category(category: str, limit: int = 10, db: Session = Depends(get_db)):
    """
    ดึงข้อมูลข่าวโดยระบุหมวดหมู่ (เช่น business, crypto)
    """
    news = db.query(FinancialNews)\
             .filter(FinancialNews.category == category)\
             .order_by(FinancialNews.published_at.desc())\
             .limit(limit).all()
    return news