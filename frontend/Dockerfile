# ใช้ Node.js เวอร์ชั่น 18
FROM node:18-alpine

WORKDIR /app

# คัดลอก package.json และติดตั้ง Dependencies
COPY package*.json ./
RUN npm install

# คัดลอกโค้ดทั้งหมดและ Build Next.js
COPY . .
RUN npm run build

# เปิด Port 3000
EXPOSE 3000

# คำสั่งรันหน้าเว็บ
CMD ["npm", "start"]