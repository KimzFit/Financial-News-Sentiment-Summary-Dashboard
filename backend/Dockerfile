# ใช้ Python 3.10 เวอร์ชั่น slim เพื่อให้ขนาดไฟล์เล็ก
FROM python:3.10-slim

# ตั้งค่า Directory ทำงานใน Container
WORKDIR /app

# 1. ติดตั้ง uv ก่อน (แนะนำวิธีดึง Binary มาจาก Official Image จะรวดเร็วและ Image เล็กกว่า)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# คัดลอกไฟล์ requirements
COPY pyproject.toml .
# หากคุณมีไฟล์ uv.lock ในโปรเจกต์ แนะนำให้ Uncomment บรรทัดด้านล่างนี้ด้วยครับ
COPY uv.lock .

# ติดตั้ง Library
RUN uv sync --frozen --no-dev

# คัดลอกโค้ดทั้งหมดในโฟลเดอร์ backend ไปไว้ใน Container
COPY . .

# เปิด Port 8000
EXPOSE 8000

# 2. แก้ไขคำสั่งรัน โดยใช้ uv run เพื่อเรียก uvicorn จากใน .venv
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]