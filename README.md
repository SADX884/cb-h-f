# ✨ YOUSSEF GPT

مساعد ذكاء اصطناعي احترافي بواسطة Mido ❤️

---

## 📁 هيكل المشروع

```
📦 YOUSSEF-GPT/
 ┣ 📄 index.html        ← موقع الشات الكامل
 ┣ 🐍 YOUSSEF_GPT.py   ← بوت Python للتيرمنال
 ┣ 🔑 .env              ← مفتاح API (لا يُرفع!)
 ┣ 🖼️ YOUSSEF.png      ← صورة الباك جروند
 ┗ 📄 .gitignore        ← حماية الملفات السرية
```

---

## 🚀 تشغيل الموقع

### 1. احصل على مفتاح Groq مجاني
- اذهب: https://console.groq.com
- سجل ← API Keys ← Create API Key

### 2. افتح index.html وعدّل هذا السطر
```js
const GROQ_KEY = "gsk_xxxxxxxxxx";  // ← مفتاحك هنا
```

### 3. ارفع على GitHub Pages
```bash
git init
git add index.html YOUSSEF.png README.md .gitignore
git commit -m "YOUSSEF GPT 🚀"
git remote add origin https://github.com/USERNAME/youssef-gpt.git
git push -u origin main
```
ثم: Settings → Pages → Branch: main → Save

---

## 🐍 تشغيل Python

```bash
pip install requests python-dotenv
```

افتح `.env` وحط مفتاحك:
```
GROQ_API_KEY=gsk_xxxxxxxxxx
```

شغّل:
```bash
python YOUSSEF_GPT.py
```

---

**بواسطة Mido ❤️**
