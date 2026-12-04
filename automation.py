import os
import requests

# المفاتيح من Secrets
AI_API_KEY = os.environ.get("AI_API_KEY")
FACEBOOK_PAGE_ID = os.environ.get("FACEBOOK_PAGE_ID")
FACEBOOK_PAGE_TOKEN = os.environ.get("FACEBOOK_PAGE_TOKEN")

def stage_1_make_content():
    print("Reading PROMPT.txt...")
    with open("PROMPT.txt", "r", encoding="utf-8") as f:
        prompt = f.read()

    print("Calling Groq...")
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {AI_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    r = requests.post(url, headers=headers, json=data, timeout=60)
    print("Groq status:", r.status_code)
    print("Groq response:", r.text[:1000])

    if r.status_code != 200:
        raise Exception(f"Groq Error: {r.text}")

    result = r.json()
    content = result["choices"][0]["message"]["content"]
    print("Content created successfully!")
    return content

def stage_2_post_to_facebook(text):
    print("Posting to Facebook...")
    url = f"https://graph.facebook.com/v19.0/{FACEBOOK_PAGE_ID}/feed"
    data = {
        "message": text,
        "access_token": FACEBOOK_PAGE_TOKEN
    }
    r = requests.post(url, data=data, timeout=60)
    print("Facebook status:", r.status_code)
    print("Facebook response:", r.text)
    if r.status_code != 200:
        raise Exception(f"Facebook Error: {r.text}")
    print("Posted successfully!")

if __name__ == "__main__":
    content = stage_1_make_content()
    print("--- CONTENT ---")
    print(content)
    print("--- END ---")
    stage_2_post_to_facebook(content)
