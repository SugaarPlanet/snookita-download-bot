import telebot
API_TOKEN = "8086458846:AAFXtMvK1wV7x3n3gH7aHvXK5aJ9bK9bK9b"
bot = telebot.TeleBot(API_TOKEN)
@bot.message_handler(commands=['start'])
def start(message): bot.reply_to(message, "Bot ON")
bot.polling(none_stop=True)