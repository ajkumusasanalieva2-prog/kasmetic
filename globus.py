import telebot
from telebot import types
TOKEN = "7586993168:AAEEiNsyFJ59C15v5W7whrflhstkjWdGXpI"
bot=telebot.TeleBot(TOKEN)
products = {
    "potato": {"name": "Картошка 🥔", "price": 100, "photo": "https://cdn.pixabay.com/photo/2016/03/05/19/02/potatoes-1238256_960_720.jpg"},
    "carrot": {"name": "Морковь 🥕", "price": 80, "photo": "https://cdn.pixabay.com/photo/2018/06/21/13/59/carrots-3480413_960_720.jpg"},
    "tomato": {"name": "Помидор 🍅", "price": 120, "photo": "https://cdn.pixabay.com/photo/2018/01/15/07/51/tomatoes-3083413_960_720.jpg"},
    "cucumber": {"name": "Огурец 🥒", "price": 90, "photo": "https://cdn.pixabay.com/photo/2017/04/04/18/52/cucumbers-2208703_960_720.jpg"},
    "onion": {"name": "Лук 🧅", "price": 70, "photo": "https://cdn.pixabay.com/photo/2018/09/11/12/24/onions-3667239_960_720.jpg"},
}

user_data = {}

async def start(update: types.Update,):
    keyboard = [[types.InlineKeyboardButton(p["name"], callback_data=f"buy_{k}")] for k, p in products.items()]
    await update.message.reply_text("Выберите товар:", reply_markup=types.InlineKeyboardMarkup(keyboard))

    query = update.callback_query
    await query.answer()
    data = query.data
    uid = query.from_user.id

    if data.startswith("buy_"):
        key = data[4:]
        user_data[uid] = {"item": key, "qty": 1}
        await show_qty(query, key, 1)

    elif data.startswith("qty_"):
        qty = int(data[4:])
        user_data[uid]["qty"] = qty
        await show_qty(query, user_data[uid]["item"], qty)

    elif data == "confirm":
        item = user_data[uid]["item"]
        qty = user_data[uid]["qty"]
        p = products[item]
        total = p["price"] * qty
        text = f"🧾 *Чек*\nТовар: {p['name']}\nКол-во: {qty}\nИтого: {total} сом\nСтатус: Заказ принят ✅"
        await query.message.delete()
        await query.message.reply_photo(p["photo"], caption=text, parse_mode="Markdown")
        user_data.pop(uid)

    elif data == "back":
        await start(query,)

async def show_qty(query, key, qty):
    kb = [
        [types.InlineKeyboardButton("-", callback_data=f"qty_{max(1, qty - 1)}"),
        types.InlineKeyboardButton(f"{qty}", callback_data="none"),
        types.InlineKeyboardButton("+", callback_data=f"qty_{qty + 1}")],
        [types.InlineKeyboardButton("Подтвердить", callback_data="confirm")],
    [types.InlineKeyboardButton("Назад", callback_data="back")]
    ]
    name = products[key]["name"]
    await query.edit_message_text(f"{name}\nВыберите количество: {qty}", reply_markup=types.InlineKeyboardMarkup(kb))

    ()