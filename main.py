import telebot
import os

bot = telebot.TeleBot("8442666299:AAFE9uElziF5eME7UsvqiAhfXbnFXygqoFY")
@bot.message_handler(commands=['start'])
def send_hello(message):
    bot.send_message(message.chat.id,"Hello choose your image /mem1  /mem2  /mem3")
@bot.message_handler(commands=['mem1'])
def send_mem1(message):
    # строим путь относительно main.py
    path = os.path.join(os.path.dirname(__file__), "images", "meme1.webp")
    try:
        with open(path, "rb") as f:
            bot.send_photo(message.chat.id, f)
    except FileNotFoundError:
        bot.send_message(message.chat.id, "Мем не найден! Проверьте файл и путь.")
@bot.message_handler(commands=['mem2'])
def send_mem2(message):
    path = os.path.join(os.path.dirname(__file__),"images","meme2.jpeg")
    try:
        with open(path,"rb") as f:
            bot.send_photo(message.chat.id,f)
    except FileNotFoundError:
        bot.send_message(message.chat.id,"Error")
@bot.message_handler(commands=['mem3'])
def send_mem2(message):
    path = os.path.join(os.path.dirname(__file__),"images","meme3.jpeg")
    try:
        with open(path,"rb") as f:
            bot.send_photo(message.chat.id,f)
    except FileNotFoundError:
        bot.send_message(message.chat.id,"Error")
bot.polling()