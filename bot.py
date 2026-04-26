import telebot

TOKEN = "8788912171:AAFQjF3HYz3hSAwFfKWxunF_5PSIbIJCge4"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я бот-эхо. Напиши что-нибудь.")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, f"Ты написал: {message.text}")

print("Бот запущен. Жду сообщения...")
bot.infinity_polling()
