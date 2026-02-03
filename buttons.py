from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def menu_btn():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton(text='🌐 Wikipedia')
    btn2 = KeyboardButton(text='🌎 Countries')
    btn3 = KeyboardButton(text='⛅ Weather')

    markup.add(btn1, btn2, btn3)

    return markup
