import telebot
from movie_api import get_movie
from base import main_keyboard

TOKEN = "8539624857:AAHOBKHZS0wT70BzJJLFd7UFi2KPSPBPrLE"

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "سلام 👋\nیکی از گزینه‌ها را انتخاب کن:",
        reply_markup=main_keyboard()
    )


@bot.message_handler(func=lambda m: True)
def handle_all(message):

    # وقتی کاربر روی دکمه جستجو کلیک کند
    if message.text == "🔎 جستجوی فیلم":
        msg = bot.send_message(message.chat.id, "🎬 نام فیلم را بنویس:")
        bot.register_next_step_handler(msg, send_movie)

    elif message.text == "ℹ️ راهنما":
        bot.send_message(message.chat.id, "نام فیلم را جستجو کن 🎬")

    else:
        bot.send_message(
            message.chat.id,
            "یکی از دکمه‌ها را انتخاب کن 👇",
            reply_markup=main_keyboard()
        )

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    if call.data == "search":
        msg = bot.send_message(call.message.chat.id, "🎬 نام فیلم را بنویس:")
        bot.register_next_step_handler(msg, send_movie)

    elif call.data == "help":
        bot.send_message(call.message.chat.id, "نام فیلم را جستجو کن 🎬")

    elif call.data == "top":
        bot.send_message(call.message.chat.id, "🔥 بزودی...")

    elif call.data == "genre":
        bot.send_message(call.message.chat.id, "🎭 بزودی...")

    elif call.data == "suggest":
        bot.send_message(call.message.chat.id, "🎬 بزودی...")
def send_movie(message):
    title = message.text.strip()
    movie = get_movie(title)

    if movie:
        bot.send_message(message.chat.id, movie)
    else:
        bot.send_message(message.chat.id, "❌ فیلم پیدا نشد")

    # بعد از نمایش نتیجه دوباره کیبورد نشان داده شود
    bot.send_message(
        message.chat.id,
        "👇 انتخاب بعدی:",
        reply_markup=main_keyboard()
    )


print("Bot is running...")
bot.infinity_polling()