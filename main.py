import telebot
from telebot import types

bot = telebot.TeleBot('8564449585:AAH7GHfR2ETD8LMCrKzSv5qaqKG_EQTW35s')

todo_lists = {}
user_state = {}

def main_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("Добавить", "Показать")
    kb.add("Удалить", "Очистить")
    return kb

#старт
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,"Привет чем могу помочь?.\nВыбери действие:", reply_markup=main_keyboard())

    inline = types.InlineKeyboardMarkup()
    inline.add(types.InlineKeyboardButton(text='Перейти на BrickLink', url='https://www.bricklink.com/v2/main.page'))
    bot.send_message(message.chat.id, "Полезные ссылки:", reply_markup=inline)

#олч
@bot.message_handler(commands=['olx'])
def olx(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Перейти на OLX', url='https://www.olx.kz/list/user/e21G2/'))
    bot.send_message(message.chat.id, 'Открыть профиль OLX:', reply_markup=markup)

#кнопка Добавить
@bot.message_handler(func=lambda m: m.text == "Добавить")
def add_button(message):
    user_state[message.chat.id] = "add"
    bot.send_message(message.chat.id,"Напиши, что добавить:", reply_markup=types.ReplyKeyboardRemove())

#кнопка Показать
@bot.message_handler(func=lambda m: m.text == "Показать")
def show(message):
    items = todo_lists.get(message.chat.id, [])

    if not items:
        bot.send_message(message.chat.id,"Список пуст", reply_markup=main_keyboard())
        return
    text = "Список:\n"
    for i, item in enumerate(items, 1): text += f"{i}. {item}\n"
    bot.send_message(message.chat.id, text, reply_markup=main_keyboard())

#кнопка Удалить
@bot.message_handler(func=lambda m: m.text == "Удалить")
def delete(message):
    user_state[message.chat.id] = "remove"
    bot.send_message(message.chat.id,"Напиши номер, который удалить:", reply_markup=types.ReplyKeyboardRemove())

#кнопка Очистить
@bot.message_handler(func=lambda m: m.text == "Очистить")
def clear(message):
    todo_lists[message.chat.id] = []
    bot.send_message(message.chat.id,"Список очищен", reply_markup=main_keyboard())

#текст ввеленный
@bot.message_handler(func=lambda m: True)
def text(message):
    chat_id = message.chat.id
    state = user_state.get(chat_id)

    if state == "add":
        todo_lists.setdefault(chat_id, []).append(message.text)
        bot.send_message(chat_id,"Добавлено в список", reply_markup=main_keyboard())
        user_state.pop(chat_id)

    elif state == "remove":
        try:
            index = int(message.text) - 1
            removed = todo_lists.get(chat_id, []).pop(index)
            bot.send_message(chat_id,f"Удалено: {removed}", reply_markup=main_keyboard())
        except:
            bot.send_message(chat_id,"Ошибка. Напиши номер из списка.",reply_markup=main_keyboard())
        user_state.pop(chat_id, None)

bot.polling(none_stop=True)
