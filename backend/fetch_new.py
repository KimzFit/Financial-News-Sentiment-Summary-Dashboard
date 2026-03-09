import requests
from database import SessionLocal, FinancialNews
from datetime import datetime
from NLP_Model.nlp_processor import analyze_and_summarize
from config import config

API_KEY = config.NEWS_API_KEY
CATEGORY = "business"

def fetch_and_store_news():
    print("Fetching news from API...")
    url = f"https://newsapi.org/v2/top-headlines?category={CATEGORY}&language=en&apiKey={API_KEY}"
    response = requests.get(url)
    
    if response.status_code != 200:
        print("Error fetching API")
        return

    articles = response.json().get("articles", [])
    db = SessionLocal()
    saved_count = 0
    
    for article in articles:
        existing_news = db.query(FinancialNews).filter(FinancialNews.title == article['title']).first()
        
        if not existing_news:
            content_to_process = article['content'] or article['description']
            
            # --- ข้ามข่าวที่ไม่มีเนื้อหา ---
            if not content_to_process:
                continue

            print(f"Processing NLP for: {article['title']}")
            # --- ประมวลผลผ่านโมเดล AI ---
            summary, label, score = analyze_and_summarize(content_to_process)
            
            pub_date = datetime.strptime(article['publishedAt'], "%Y-%m-%dT%H:%M:%SZ")
            
            new_article = FinancialNews(
                title=article['title'],
                url=article['url'],
                published_at=pub_date,
                category=CATEGORY,
                content=content_to_process,
                summary=summary,               # <--- บันทึกผลสรุป
                sentiment_label=label,         # <--- บันทึก Sentiment
                sentiment_score=score          # <--- บันทึกคะแนน
            )
            db.add(new_article)
            saved_count += 1
            
    db.commit()
    db.close()
    print(f"Successfully processed and saved {saved_count} articles.")

if __name__ == "__main__":
    fetch_and_store_news()