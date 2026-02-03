from telebot import TeleBot
from telebot.types import Message, ReplyKeyboardRemove
from buttons import menu_btn
import wikipedia
from functions_bot import country_info, weather_info

wikipedia.set_lang('en')

TOKEN = ''

bot = TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def command_start(message: Message):
    chat_id = message.chat.id
    username = message.from_user.username
    bot.send_message(chat_id, f'''Hello {username}.
This is an information bot.
Choose one option.''', reply_markup=menu_btn())


@bot.message_handler(regexp='🌐 Wikipedia')
def reaction_wikipedia(message: Message):
    chat_id = message.chat.id
    msg_id = message.message_id
    bot.delete_message(chat_id, msg_id)
    bot.send_message(chat_id, 'Enter your request to find from Wikipedia', reply_markup=ReplyKeyboardRemove())
    bot.register_next_step_handler(message, get_info_wikipedia)


def get_info_wikipedia(message: Message):
    chat_id = message.chat.id
    text = message.text
    try:
        result = wikipedia.summary(text, sentences=200)
    except:
        result = 'From your request nothing is found. Try again'

    bot.send_message(chat_id, result, reply_markup=menu_btn())


@bot.message_handler(regexp='🌎 Countries')
def reaction_country(message: Message):
    chat_id = message.chat.id
    msg_id = message.message_id
    bot.delete_message(chat_id, msg_id)
    bot.send_message(chat_id, 'Enter the name of country to get information about country',
                     reply_markup=ReplyKeyboardRemove())
    bot.register_next_step_handler(message, get_info_country)


def get_info_country(message: Message):
    chat_id = message.chat.id
    text = message.text
    try:
        result = country_info(text)
    except:
        result = 'From your request nothing is found. Try again'

    bot.send_message(chat_id, result, reply_markup=menu_btn())


@bot.message_handler(regexp='⛅ Weather')
def reaction_country(message: Message):
    chat_id = message.chat.id
    msg_id = message.message_id
    bot.delete_message(chat_id, msg_id)
    bot.send_message(chat_id, 'Enter the name of city to get information about weather',
                     reply_markup=ReplyKeyboardRemove())
    bot.register_next_step_handler(message, get_info_weather)


def get_info_weather(message: Message):
    chat_id = message.chat.id
    text = message.text
    try:
        result = weather_info(text)
    except:
        result = 'From your request nothing is found. Try again'

    bot.send_message(chat_id, result, reply_markup=menu_btn())


bot.infinity_polling()
