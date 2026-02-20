from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_keyboard():
    keyboard = InlineKeyboardMarkup()

    btn1 = InlineKeyboardButton("🔎 جستجوی فیلم", callback_data="search")
    btn2 = InlineKeyboardButton("🎬 فیلم‌های پیشنهادی", callback_data="suggest")
    btn3 = InlineKeyboardButton("⭐ برترین‌ها", callback_data="top")
    btn4 = InlineKeyboardButton("🎭 ژانرها", callback_data="genre")
    btn5 = InlineKeyboardButton("ℹ️ راهنما", callback_data="help")

    keyboard.add(btn1)
    keyboard.add(btn2, btn3)
    keyboard.add(btn4, btn5)

    return keyboard