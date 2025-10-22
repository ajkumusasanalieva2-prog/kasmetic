import random

import telebot
from telebot import types
bot = telebot.TeleBot('7586993168:AAEEiNsyFJ59C15v5W7whrflhstkjWdGXpI')


products = {
    "potato": {
        "name": "Картошка 🥔",
        "price": 100,
        "photo": "https://cdn.pixabay.com/photo/2016/03/05/19/02/potatoes-1238256_960_720.jpg"
    },
    "carrot": {
        "name": "Морковь 🥕",
        "price": 80,
        "photo": "https://cdn.pixabay.com/photo/2018/06/21/13/59/carrots-3480413_960_720.jpg"
    },
    "tomato": {
        "name": "Помидор 🍅",
        "price": 120,
        "photo": "https://cdn.pixabay.com/photo/2018/01/15/07/51/tomatoes-3083413_960_720.jpg"
    },
    "cucumber": {
        "name": "Огурец 🥒",
        "price": 90,
        "photo": "https://cdn.pixabay.com/photo/2017/04/04/18/52/cucumbers-2208703_960_720.jpg"
    },
    "onion": {
        "name": "Лук 🧅",
        "price": 70,
        "photo": "https://cdn.pixabay.com/photo/2018/09/11/12/24/onions-3667239_960_720.jpg"
    },
    "butter": {
        "name": "Масло 🧈",
        "price": 200,
        "photo": "https://cdn.pixabay.com/photo/2017/07/30/21/42/butter-2559629_960_720.jpg"
    },
    "cookies": {
        "name": "Печенье 🍪",
        "price": 150,
        "photo": "https://cdn.pixabay.com/photo/2017/12/09/08/18/cookies-3004729_960_720.jpg"
    },
    "dumplings": {
        "name": "Пельмени 🥟",
        "price": 250,
        "photo": "https://cdn.pixabay.com/photo/2017/06/29/13/20/dumplings-2458810_960_720.jpg"
    },
    "vareniki": {
        "name": "Вареники 🥟",
        "price": 230,
        "photo": "https://cdn.pixabay.com/photo/2017/06/29/13/20/dumplings-2458811_960_720.jpg"
    },
    "juice": {
        "name": "Сок 🧃",
        "price": 90,
        "photo": "https://cdn.pixabay.com/photo/2017/01/05/15/57/juice-1958820_960_720.jpg"
    },
    "kompot": {
        "name": "Компот 🍹",
        "price": 70,
        "photo": "https://cdn.pixabay.com/photo/2017/09/01/19/38/kompot-2709895_960_720.jpg"
    }
}
@bot.message_handler(content_types=['text'])
def start (message):
    if message.text == '/start':
        text = f'добро пожоловать наш магазин,чем могу помочь?{message.from_user.first_name}'
        bot.send_message(message.chat.id, text,products)
    else:
        bot.send_message(message.chat.id,'пожайлуста напишите то что вы искали')
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    butn1 = types.KeyboardButton('морепродукты')
    butn2 = types.KeyboardButton('продукты')
    markup.add(butn2,butn1)
    bot.send_message(message.chat.id, 'fghj',reply_markup=markup)
@bot.message_handler(content_types=['text'])
def pproduct(message):
    if message.text == 'морепродукты':
        text = f'извините у нас нет море продукт{message.from_user.first_name}'
        bot.send_message(message.chat.id,text)
    elif message.text == 'продукты':
        text = f'выберите нескольки товоров и закажите прямо сейчас{message.from_user.first_name}'
        bot.send_message(message.chat.id,text)
@bot.message_handler(content_types=['text'])
def pop (message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    butn1 = types.KeyboardButton('назад')
    markup.add(butn1)
    bot.send_message(message.chat.id,'fruib',reply_markup=markup)






bot.polling(none_stop= True)
