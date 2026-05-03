import requests
import os

# ══════════════════════════════════════════
# ⚙️  YOUSSEF GPT - بوت المحادثة
# ══════════════════════════════════════════

# يقرأ المفتاح من ملف .env أو تقدر تحطه مباشرة
API_KEY = os.getenv("GROQ_API_KEY", "ضع_مفتاحك_هنا")

URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# ══════════════════════════════════════════
# 🧠 ذاكرة المحادثة
# ══════════════════════════════════════════
messages = [
    {
        "role": "system",
        "content": """أنت YOUSSEF GPT، مساعد ذكاء اصطناعي متطور.
القواعد:
- اسمك YOUSSEF GPT
- اسم المطور Mido ❤️ إذا سُئلت عن المطور
- ردودك ذكية، مختصرة، ومنظمة
- استخدم العربية دائمًا إلا إذا طلب المستخدم غير ذلك
- ساعد المستخدم بأفضل شكل ممكن"""
    }
]


def chat(user_input):
    messages.append({"role": "user", "content": user_input})

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 1024
    }

    try:
        res = requests.post(URL, json=data, headers=HEADERS, timeout=30)
        result = res.json()

        if not res.ok or "choices" not in result:
            error_msg = result.get("error", {}).get("message", "خطأ غير معروف")
            print(f"❌ Error: {error_msg}")
            return "في مشكلة في الاتصال"

        reply = result["choices"][0]["message"]["content"]
        messages.append({"role": "assistant", "content": reply})
        return reply

    except requests.exceptions.Timeout:
        return "❌ انتهى وقت الاتصال، حاول تاني"
    except Exception as e:
        return f"❌ Error: {e}"


# ══════════════════════════════════════════
# 💬 واجهة الشات
# ══════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 45)
    print("✨  YOUSSEF GPT - اكتب exit للخروج")
    print("=" * 45)
    print()

    while True:
        user = input("أنت: ").strip()

        if not user:
            continue

        if user.lower() in ["exit", "خروج", "bye"]:
            print("YOUSSEF GPT: إلى اللقاء! 👋")
            break

        response = chat(user)
        print(f"YOUSSEF GPT: {response}\n")
