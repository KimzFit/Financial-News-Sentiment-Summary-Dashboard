"use client"; // ระบุว่าเป็น Client Component เพื่อให้ใช้ React Hooks ได้

import { useEffect, useState } from "react";
import axios from "axios";
import { PieChart, Pie, Cell, Tooltip, Legend, ResponsiveContainer } from "recharts";

// กำหนดประเภทของข้อมูล (TypeScript)
interface NewsItem {
  id: number;
  title: string;
  url: string;
  summary: string;
  sentiment_label: string;
  sentiment_score: number;
  published_at: string;
}

interface TrendItem {
  name: string;
  value: number;
  color: string;
}

export default function Dashboard() {
  const [news, setNews] = useState<NewsItem[]>([]);
  const [trendData, setTrendData] = useState<TrendItem[]>([]);
  const [loading, setLoading] = useState(true);

  // ดึงข้อมูลจาก FastAPI ทันทีที่โหลดหน้าเว็บ
  useEffect(() => {
    const fetchData = async () => {
      try {
        // 1. ดึงรายการข่าว
        const newsRes = await axios.get("http://127.0.0.1:8000/api/news?limit=5");
        setNews(newsRes.data);

        // 2. ดึงข้อมูลเทรนด์เพื่อทำกราฟ
        const trendRes = await axios.get("http://127.0.0.1:8000/api/sentiment/trend");
        
        // แปลงข้อมูลให้อยู่ในรูปแบบที่ Recharts ต้องการ
        const chartData = [
          { name: "Positive", value: trendRes.data.positive || 0, color: "#10B981" }, // สีเขียว
          { name: "Negative", value: trendRes.data.negative || 0, color: "#EF4444" }, // สีแดง
          { name: "Neutral", value: trendRes.data.neutral || 0, color: "#9CA3AF" },   // สีเทา
        ];
        setTrendData(chartData);
        
      } catch (error) {
        console.error("Error fetching data:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div className="p-10 text-center text-xl">กำลังโหลดข้อมูลตลาด...</div>;

  return (
    <main className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-800 mb-8">📈 Financial News Sentiment Dashboard</h1>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          {/* ส่วนที่ 1: กราฟแสดงแนวโน้มอารมณ์ตลาด (Sentiment Trend) */}
          <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 col-span-1">
            <h2 className="text-xl font-semibold mb-4 text-gray-700">Market Sentiment Trend</h2>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={trendData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    paddingAngle={5}
                    dataKey="value"
                  >
                    {trendData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                  <Tooltip />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* ส่วนที่ 2: รายการข่าวพร้อม AI Summary */}
          <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 col-span-1 md:col-span-2">
            <h2 className="text-xl font-semibold mb-4 text-gray-700">Latest News & AI Summaries</h2>
            <div className="space-y-4">
              {news.map((item) => (
                <div key={item.id} className="p-4 border rounded-lg hover:shadow-md transition-shadow">
                  <div className="flex justify-between items-start mb-2">
                    <a href={item.url} target="_blank" rel="noreferrer" className="text-lg font-medium text-blue-600 hover:underline">
                      {item.title}
                    </a>
                    {/* Badge แสดงอารมณ์ข่าว */}
                    <span className={`px-3 py-1 text-sm rounded-full font-medium ${
                      item.sentiment_label === 'positive' ? 'bg-green-100 text-green-700' :
                      item.sentiment_label === 'negative' ? 'bg-red-100 text-red-700' :
                      'bg-gray-100 text-gray-700'
                    }`}>
                      {item.sentiment_label.toUpperCase()}
                    </span>
                  </div>
                  <p className="text-gray-600 text-sm mb-2">{item.summary}</p>
                  <div className="text-xs text-gray-400">
                    AI Confidence: {(item.sentiment_score * 100).toFixed(1)}% | {new Date(item.published_at).toLocaleString()}
                  </div>
                </div>
              ))}
            </div>
          </div>

        </div>
      </div>
    </main>
  );
}