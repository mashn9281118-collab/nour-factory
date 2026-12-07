import os
import requests
import datetime

# 1. قراءة المفتاح
API_KEY = os.environ.get("GEMINI_API_KEY", "")
print(f"START TODAY={datetime.date.today()} KEY_LEN={len(API_KEY)}")

if not API_KEY:
    print("FATAL: NO API KEY")
    raise SystemExit(1)

# 2. نجيب فكرة فيديو من جيميناي
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"
payload = {
    "contents": [{"parts": [{"text": "اكتبي فكرة فيديو قصير بالعربي المصري عن نصيحة يومية، عنوان جذاب + سكريبت 30 ثانية + 3 هاشتاجات"}]}]
}

print("Calling Gemini...")
res = requests.post(url, json=payload, timeout=60)
print(f"Gemini Status: {res.status_code}")

if res.status_code != 200:
    print(f"Gemini Error: {res.text[:500]}")
    raise SystemExit(1)

text = res.json()["candidates"][0]["content"]["parts"][0]["text"]
print("--- VIDEO SCRIPT ---")
print(text)

# 3. حفظ الفيديو كملف نصي دلوقتي عشان نتأكد انه اشتغل
os.makedirs("output", exist_ok=True)
with open("output/video_1.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("SUCCESS: 1 VIDEO DONE")
