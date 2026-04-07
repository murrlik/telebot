# IDE + python (3.14)
# interpretator -> garbage collector
# compilator -> machine code ->

import telebot
from telebot import types
import os

bot = telebot.TeleBot(os.environ.get('TOKEN'))


@bot.message_handler(commands=['start'])
def start_msg(message):
    # remove_markup = types.ReplyKeyboardRemove()
    inline_markup = types.InlineKeyboardMarkup()
    inline_button = types.InlineKeyboardButton('Кнопка', callback_data='yes')
    inline_markup.add(inline_button)
    bot.send_message(message.chat.id, f'Привет, я бот ... я делаю ...', reply_markup=inline_markup)


@bot.message_handler(commands=['button'])
def button_msg(message):
    markup = types.ReplyKeyboardMarkup()
    button1 = types.KeyboardButton('Главное меню')
    markup.add(button1)
    bot.send_message(message.chat.id, 'Воспользуйся клавиатурой', reply_markup=markup)


@bot.message_handler(commands=['send'])
def send_msg(message):
    bot.send_message(message.chat.id, 'Данные сохранены')


@bot.callback_query_handler(func=lambda call: call.data == 'yes')
def yes_btn(call):
    bot.send_message(call.message.chat.id, 'Окей')


@bot.message_handler(func=lambda message: message.text == 'Главное меню')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Кнопка 1')
    button2 = types.KeyboardButton('Кнопка 2')
    button3 = types.KeyboardButton('Кнопка 3')
    button4 = types.KeyboardButton('Кнопка 4')
    button5 = types.KeyboardButton('Кнопка 5')
    markup.add(button1, button2)
    markup.add(button3, button4, button5)
    bot.send_message(message.chat.id, '...', reply_markup=markup)


bot.infinity_polling()
