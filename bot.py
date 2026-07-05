import telebot
import os

TOKEN = os.getenv("TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Бот работает 24/7 🔥")

@bot.message_handler(commands=['enc'])
def enc(message):
    text = message.text.replace("/enc ", "")
    bot.send_message(message.chat.id, "Ты написал: " + text)

bot.polling(none_stop=True, interval=0)
