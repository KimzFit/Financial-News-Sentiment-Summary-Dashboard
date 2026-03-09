from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

print("กำลังโหลดโมเดล NLP... (อาจใช้เวลาเล็กน้อยในการรันครั้งแรก)")

# 1. โมเดลสำหรับวิเคราะห์อารมณ์ข่าวการเงินโดยเฉพาะ (FinBERT)
# (ส่วนนี้ใช้ pipeline ได้ตามปกติ เพราะทำงานผ่านไปได้แล้ว)
sentiment_analyzer = pipeline("sentiment-analysis", model="ProsusAI/finbert")

# 2. โมเดลสำหรับสรุปข้อความ (BART)
# เปลี่ยนจาก pipeline มาเป็นโหลดโมเดลตรงๆ เพื่อแก้ปัญหา KeyError
model_name = "facebook/bart-large-cnn"
print("กำลังโหลดโมเดล Summarizer...")
summarizer_tokenizer = AutoTokenizer.from_pretrained(model_name)
summarizer_model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def analyze_and_summarize(text):
    """
    รับข้อความข่าวเข้ามา สรุปเนื้อหา และวิเคราะห์ Sentiment
    """
    # เช็คว่าเนื้อหาสั้นเกินไปไหม ถ้าสั้นไปโมเดลอาจจะ error ได้
    if not text or len(text.split()) < 30:
        return text, "neutral", 0.0

    try:
        # Step 1: สรุปข้อความ (Summarization) ด้วยวิธีเรียกโมเดลโดยตรง
        # แปลงข้อความเป็นตัวเลข (Tokenization)
        inputs = summarizer_tokenizer(text, return_tensors="pt", max_length=1024, truncation=True)
        
        # สั่งให้โมเดลสร้างบทสรุป
        summary_ids = summarizer_model.generate(
            inputs["input_ids"], 
            max_length=130, 
            min_length=30, 
            do_sample=False
        )
        
        # แปลงตัวเลขกลับเป็นข้อความ
        summary_text = summarizer_tokenizer.decode(summary_ids[0], skip_special_tokens=True)

        # Step 2: วิเคราะห์อารมณ์ (Sentiment Analysis)
        # ใช้ข้อความที่สรุปแล้วไปวิเคราะห์ เพื่อป้องกันปัญหา Token เกินกำหนดของ FinBERT
        sentiment_out = sentiment_analyzer(summary_text)
        sentiment_label = sentiment_out[0]['label'] # ผลลัพธ์จะเป็น: positive, negative, หรือ neutral
        sentiment_score = sentiment_out[0]['score'] # ความมั่นใจของโมเดล (0.0 - 1.0)

        return summary_text, sentiment_label, sentiment_score

    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการประมวลผล NLP: {e}")
        return None, None, None

# ทดสอบรันไฟล์นี้ตรงๆ ดูก่อนได้
if __name__ == "__main__":
    sample_news = """
    Apple Inc. reported a significant drop in its quarterly revenue, missing Wall Street expectations 
    by a large margin. The decline is largely attributed to supply chain disruptions and lower demand 
    for its flagship products in the Asian market. Investors are concerned about the upcoming quarter.
    """
    summary, label, score = analyze_and_summarize(sample_news)
    print(f"\nSummary: {summary}")
    print(f"Sentiment: {label} (Score: {score:.4f})")