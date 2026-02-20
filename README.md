# 🎬 Telegram Movie Bot

ربات تلگرام جستجوی فیلم که با استفاده از Python و Telegram Bot API ساخته شده است.

## 🚀 امکانات

✅ جستجوی فیلم بر اساس نام
✅ نمایش فیلم‌های پیشنهادی
✅ نمایش فیلم‌های برتر ⭐
✅ دسته‌بندی ژانرها 🎭
✅ رابط کاربری دکمه‌ای (Inline Keyboard)
✅ پاسخ سریع و کاربرپسند

---

## 🛠 تکنولوژی‌های استفاده شده

* Python
* telebot (PyTelegramBotAPI)
* SQLite
* Telegram Bot API

---

## 📂 ساختار پروژه

```
telegram bot/
│
├── src/
│   ├── app.py
│   ├── base.py
│   ├── movie_api.py
│
├── movies.db
└── README.md
```

---

## ⚙️ نصب و اجرا

### 1️⃣ کلون کردن پروژه

```bash
git clone https://github.com/hmehdi4219-ctrl/telegram-movie-bot.git
cd telegram-movie-bot
```

### 2️⃣ ساخت محیط مجازی

```bash
python -m venv .venv
```

فعال‌سازی:

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

### 3️⃣ نصب کتابخانه‌ها

```bash
pip install pyTelegramBotAPI
```

### 4️⃣ قرار دادن توکن ربات

در فایل `app.py` توکن ربات تلگرام خود را قرار دهید:

```python
TOKEN = "YOUR_BOT_TOKEN"
```

### 5️⃣ اجرای ربات

```bash
python src/app.py
```

---

## 🤖 نحوه استفاده

در تلگرام دستور زیر را ارسال کنید:

```
/start
```

سپس از دکمه‌ها برای جستجو و مشاهده فیلم‌ها استفاده کنید.

---

## 👨‍💻 توسعه دهنده

Mehdi Mazrae

---

## ⭐ آینده پروژه

* اتصال به API واقعی فیلم 🎥
* نمایش پوستر فیلم
* ذخیره علاقه‌مندی کاربران
* افزودن زبان انگلیسی

---

اگر پروژه را دوست داشتی ⭐ بده 🙂
