import telebot
from telebot import types
import random

TOKEN = "8657331343:AAG1zKxSLTwLwJDm9VnvayQH_VlboK7uSTE"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Привет")
    btn2 = types.KeyboardButton("Погода")
    btn3 = types.KeyboardButton("Помощь")
    btn4 = types.KeyboardButton("О боте")
    keyboard.add(btn1, btn2)
    keyboard.add(btn3, btn4)
    bot.send_message(message.chat.id, "Выбери действие:", reply_markup=keyboard)

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == "Привет":
        greetings = [
            f"Привет, {message.from_user.first_name}!",
            f"Здравствуй, {message.from_user.first_name}!",
            f"Рад тебя видеть, {message.from_user.first_name}!",
            f"Хеллоу, {message.from_user.first_name}!"
        ]
        bot.send_message(message.chat.id, random.choice(greetings))

    elif message.text == "Погода":
        bot.send_message(message.chat.id, "Сегодня солнечно +25°C ☀️")

    elif message.text == "Помощь":
        bot.send_message(message.chat.id, "Я бот с кнопками. Нажми на кнопку!")

    elif message.text == "О боте":
        bot.send_message(message.chat.id, "Я бот Гений, детище Евгения, он меня создал и я его фанат, лол")

    else:
        bot.send_message(message.chat.id, "Я не понимаю. Используй кнопки!")

print("Бот с кнопками запущен!")
bot.polling()
