import os
import requests
import json
import random
from datetime import datetime

# ============ الإعدادات ============
PAGE_ID = os.environ["FACEBOOK_PAGE_ID"]
FB_TOKEN = os.environ["FACEBOOK_PAGE_TOKEN"]
AI_KEY = os.environ["AI_API_KEY"]  # مفتاح الذكاء الاصطناعي

FOOTER = "\n\nربنا يرحم صاحب المحتوى، واطلبوا له الرحمة والمغفرة، ومتنسوش الفاتحة، علشان ربنا يفتح عليكو أبواب الخير والبركة والرزق."

# ============ المرحلة 1: إنتاج اليوم ============
def stage_1_make_content():
    print("=== المرحلة 1: بدأت ===")
    # بنقرأ البرومبت الثابت بتاعك
    with open("PROMPT.txt", "r", encoding="utf-8") as f:
        factory_prompt = f.read()

    # بنبعت البرومبت + أمر إنتاج اليوم
    # هنا بنكلم ميتا عن طريق الـ API بنفس البرومبت بتاعك
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {AI_KEY}", "Content-Type": "application/json"}
    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": factory_prompt},
            {"role": "user", "content": "إنتاج اليوم"}
        ],
        "temperature": 0.9
    }
    r = requests.post(url, headers=headers, json=data, timeout=120)
    content = r.json()["choices"][0]["message"]["content"]
    print("المرحلة 1 خلصت - تم إنتاج المحتوى")
    # بنحفظ المحتوى عشان المرحلة 2 تاخده
    with open("today_content.txt", "w", encoding="utf-8") as f:
        f.write(content)
    return content

# ============ المرحلة 2: إنتاج الصورة ============
def stage_2_make_image(content):
    print("=== المرحلة 2: بدأت ===")
    # بناخد عنوان العمل من المحتوى ونعمل بيه صورة
    # بنستخدم خدمة توليد صور مجانية
    prompt_image = "Islamic spiritual peaceful light, mosque, warm light, cinematic, no text"
    img_url = f"https://image.pollinations.ai/prompt/{prompt_image}?width=1080&height=1080&seed={random.randint(1,999999)}"
    r = requests.get(img_url, timeout=60)
    with open("today.jpg", "wb") as f:
        f.write(r.content)
    print("المرحلة 2 خلصت - تم إنتاج الصورة")
    return "today.jpg"

# ============ المرحلة 3: النشر على نور المسلم ============
def stage_3_publish(content, image_path):
    print("=== المرحلة 3: بدأت ===")
    caption = content + FOOTER
    # لو المحتوى طويل قوي للفيسبوك، بناخد أول 2000 حرف + الخاتمة
    if len(caption) > 4000:
        caption = content[:3500] + FOOTER

    url = f"https://graph.facebook.com/v19.0/{PAGE_ID}/photos"
    with open(image_path, "rb") as f:
        r = requests.post(url, data={
            "message": caption,
            "access_token": FB_TOKEN,
            "published": True
        }, files={"source": f})
    print(r.status_code)
    print(r.text)
    if r.status_code == 200:
        print("المرحلة 3 خلصت - تم النشر على نور المسلم - ويرجع من الأول تاني")
    return r.status_code == 200

# ============ تشغيل المصنع كله ============
if __name__ == "__main__":
    content = stage_1_make_content()
    image = stage_2_make_image(content)
    stage_3_publish(content, image)
