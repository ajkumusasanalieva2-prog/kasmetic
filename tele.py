import random
from telebot import types
import telebot

bot = telebot.TeleBot('8482775206:AAH4-4-cE7FbWPpua3NWrJvgjWdh-zByhCk')
compliment = [
"У тебя очень тёплая улыбка 😊"  ,
"Ты выглядишь прекрасно сегодня ✨",
"c тобой легко и приятно общаться 🫶",
"У тебя очень добрые глаза 👀💖",
"Ты умна и это чувствуется 🧠💡",
"Твой стиль — просто вау 😍👗",
"С тобой всегда интересно 🤍🎯",
"У тебя крутая энергия ⚡️😄 ",
" Ты умеешь вдохновлять ✨🙌" ,
"Ты делаешь мир лучше ☀️🌍",
]
@bot.message_handler(content_types=['photo'])
def handler_photo(message):
    compliments = random.choices(compliment)
    bot.send_message(message.chat.id,compliments)
@bot.message_handler(content_types=['text'])
def set_user(message):
        if message.text == '/start':
            text = f' саламатсызбы кандайсыз{message.from_user.first_name}'
            bot.send_message(message.chat.id,text)
        elif message.text == 'маалымат':
            bot.send_message(message.chat.id,'сизге эмне кызык болуп жатат ')
        elif message.text == 'сурот':
            bot.send_photo(message.chat.id, open('/home/aikumush/Рабочий стол/telebot_36/media/img/heko.png', 'rb'))
        elif message.text == "музыка":
            bot.send_audio(message.chat.id,open('/home/aikumush/Рабочий стол/telebot_36/media/audio/KhaliF-Every Day (2).mp3','rb'))
        elif message.text == "видео":
            bot.send_video(message.chat.id,open('/home/aikumush/Рабочий стол/telebot_36/media/video/aikumush.webm','rb'))
        else:
            bot.send_message(message.text.id,'кечирксиз тушунукту кылып жызынызч бесите уже')

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    butn1 = types.KeyboardButton('привет ')
    butn2 = types.KeyboardButton('как дела')
    butn3 = types.KeyboardButton("что делаешь")
    butn4 = types.KeyboardButton("другое")
    markup.add(butn2,butn3,butn4,butn1)
    bot.send_message(message.chat.id,'добро пожоловавть друзья', reply_markup=markup)





bot.polling(none_stop=True)