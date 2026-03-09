# 📈 Financial News Sentiment & Summary Dashboard

![Next JS](https://img.shields.io/badge/Next.js-black?style=for-the-badge&logo=next.js&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97_Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

[🇹🇭 อ่านภาษาไทยด้านล่าง / Read Thai Version Below](#-คำอธิบายโปรเจค-ภาษาไทย)

## 📖 Overview
An AI-powered Full Stack web application that automatically fetches financial news, summarizes lengthy articles, and analyzes market sentiment. This project demonstrates the integration of Data Engineering pipelines, Natural Language Processing (NLP), and modern Web Development to create an insightful dashboard for investors.

## ✨ Key Features
* **Automated Data Ingestion:** Fetches real-time financial news using NewsAPI.
* **AI-Powered NLP Pipeline:** * Summarizes long articles using `facebook/bart-large-cnn`.
  * Analyzes sentiment (Positive/Negative/Neutral) using the finance-specific `ProsusAI/finbert` model.
* **RESTful API:** A high-performance backend built with FastAPI to serve data.
* **Interactive Dashboard:** A modern, responsive UI built with Next.js and Recharts to visualize market sentiment trends and display news summaries.
* **Containerized Deployment:** Fully dockerized for seamless setup and deployment.

## 🛠️ System Architecture & Tech Stack
* **Frontend:** Next.js (App Router), Tailwind CSS, Recharts, Axios
* **Backend:** FastAPI, Uvicorn, SQLAlchemy
* **AI & Data Processing:** Python, Hugging Face `transformers`, PyTorch
* **Database:** SQLite (Easily scalable to MSSQL/PostgreSQL)
* **Infrastructure:** Docker, Docker Compose

## 🚀 Getting Started

### Prerequisites
* Docker and Docker Compose installed on your machine.
* A free API key from [NewsAPI](https://newsapi.org/).

### Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/financial-news-dashboard.git](https://github.com/your-username/financial-news-dashboard.git)
   cd financial-news-dashboard

2. Add your NewsAPI Key in .local.env file:
    ```bash
    NEWS_API_KEY = "YOUR_NEWSAPI_KEY_HERE"

3. Run the application using Docker Compose:
    ```bash
   docker-compose up -d --build

(Note: The first run may take a few minutes as it downloads the NLP models.)

4. Access the application:
     * Frontend Dashboard: http://localhost:3000
     * Backend API Docs (Swagger UI): http://localhost:8000/docs

👨‍💻 Author
Patchrapon Prompes Full Stack Developer / Computer Engineering Student
 * [LinkedIn](https://www.linkedin.com/in/patcharapon-prompes-573b3234a/ "LinkedIn Profile")
  * [GitHub](https://github.com/KimzFit "GitHub Profile")


# 🇹🇭 คำอธิบายโปรเจค (ภาษาไทย)
## 📖 ภาพรวมของโปรเจค
เว็บแอปพลิเคชันวิเคราะห์และสรุปข่าวสารการเงินด้วย AI โปรเจคนี้ถูกออกแบบมาเพื่อแสดงให้เห็นถึงทักษะการทำงานแบบ Full Stack Development ผสมผสานกับการทำ Data Pipeline และ Natural Language Processing (NLP) โดยระบบจะทำการดึงข่าวสารการลงทุน วิเคราะห์อารมณ์ของข่าว (Sentiment) และสรุปเนื้อหาให้เข้าใจง่าย แสดงผลผ่าน Dashboard ที่ทันสมัย

## ✨ ฟีเจอร์หลัก
* **ดึงข้อมูลอัตโนมัติ:** เชื่อมต่อและดึงข่าวสารการเงินล่าสุดผ่าน NewsAPI
* **ประมวลผลด้วย AI (NLP):** * สรุปเนื้อหาข่าวที่ยาวให้สั้นกระชับด้วยโมเดล BART
  * วิเคราะห์อารมณ์ของข่าวต่อตลาด (บวก/ลบ/เป็นกลาง) ด้วยโมเดล FinBERT ซึ่งถูกฝึกฝนมาสำหรับคำศัพท์การเงินโดยเฉพาะ
* **API ประสิทธิภาพสูง:** จัดการและส่งต่อข้อมูลด้วย FastAPI
* **Interactive Dashboard:** แสดงผลกราฟแนวโน้มตลาดและรายการข่าวสรุปผ่านหน้าเว็บที่สร้างด้วย Next.js
* **พร้อมใช้งานทันที:** แพ็กเกจระบบทั้งหมดด้วย Docker เพื่อให้ง่ายต่อการรันและนำไป Deploy

## 🛠️ สถาปัตยกรรมและเทคโนโลยีที่ใช้
* ส่วนหน้าบ้าน (Frontend): Next.js, Tailwind CSS, Recharts
* ส่วนหลังบ้าน (Backend): FastAPI, SQLAlchemy
* ส่วนประมวลผล AI: Python, Hugging Face transformers
* ฐานข้อมูล (Database): SQLite (ออกแบบโครงสร้าง ORM รองรับการเปลี่ยนเป็น MSSQL ได้ทันที)
* โครงสร้างพื้นฐาน (Infrastructure): Docker, Docker Compose

## 🚀 วิธีการติดตั้งและทดลองใช้งาน
1. โคลนโปรเจคนี้ลงมาที่เครื่องของคุณ
2. สมัครใช้งาน NewsAPI และนำ API Key ไปใส่ในไฟล์ backend/fetch_news.py
3. เปิด Terminal ในโฟลเดอร์โปรเจคและรันคำสั่ง:
   ```bash
    docker-compose up -d --build
4. เมื่อระบบรันเสร็จสมบูรณ์ สามารถเข้าใช้งานได้ที่:
  * หน้าเว็บ Dashboard: http://localhost:3000
  * คู่มือ API หลังบ้าน: http://localhost:8000/docs