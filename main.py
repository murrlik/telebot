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
    inline_button = types.InlineKeyboardButton('Продолжить', callback_data='yes')
    inline_markup.add(inline_button)
    bot.send_message(message.chat.id, f'Здравствуй! Давайте начнем работать', reply_markup=inline_markup)

@bot.message_handler(commands=['menu'])
def main_menu(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        button1 = types.KeyboardButton('Родитель')
        button2 = types.KeyboardButton('Ребёнок')
        markup.add(button1, button2)
        bot.send_message(message.chat.id, ' ', reply_markup=markup)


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
    bot.send_message(call.message.chat.id, 'Откройте меню кнопок слева или напишите "Главное меню"')


@bot.message_handler(func=lambda message: message.text == 'Главное меню')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Родитель')
    button2 = types.KeyboardButton('Ребёнок')
    markup.add(button1, button2)
    bot.send_message(message.chat.id, ' ', reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == 'Родитель')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Приём в 1 класс')
    button2 = types.KeyboardButton('Питание')
    button3 = types.KeyboardButton('Экзамены')
    markup.add(button1, button2, button3)
    bot.send_message(message.chat.id, ' ', reply_markup=markup)


@bot.message_handler(func=lambda message: message.text == 'Приём в 1 класс')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Закреплённые территории')
    button2 = types.KeyboardButton('Кто может пойти в 1-ый класс?')
    button3 = types.KeyboardButton('Ответственные лица')
    button4 = types.KeyboardButton('Перечень документов')
    button5 = types.KeyboardButton('Заявление в 1 класс')
    markup.add(button1, button2, button3)
    markup.add(button4, button5)
    bot.send_message(message.chat.id, ' ', reply_markup=markup)
    if message.text == 'Перечень документов':
        bot.send_message(message.chat.id, 'п.26.Порядок приема на обучение по образовательным программам начального общего, основного общего и среднего общего образования Для приема родитель(и) (законный(ые) представитель(и) ребенка или поступающий представляют следующие документы:\
- копию документа, удостоверяющего личность родителя (законного представителя) ребенка или поступающего;\
- копию свидетельства о рождении ребенка или документа, подтверждающего родство заявителя;\
- копию свидетельства о рождении полнородных и неполнородных брата и (или) сестры (в случае использования права преимущественного приема на обучение по образовательным программам начального общего образования ребенка в государственную или муниципальную образовательную организацию, в которой обучаются его полнородные и неполнородные брат и (или) сестра);\
- копию документа, подтверждающего установление опеки или попечительства (при необходимости);\
- копию документа о регистрации ребенка или поступающего по месту жительства или по месту пребывания на закрепленной территории или справку о приеме документов для оформления регистрации по месту жительства (в случае приема на обучение ребенка или поступающего, проживающего на закрепленной территории);\
- копии документов, подтверждающих право внеочередного, первоочередного приема на обучение по основным общеобразовательным программам или преимущественного приема на обучение по образовательным программам основного общего и среднего общего образования, интегрированным с дополнительными общеразвивающими программами, имеющими целью подготовку несовершеннолетних граждан к военной или иной государственной службе, в том числе к государственной службе российского казачества;\
- копию заключения психолого-медико-педагогической комиссии (при наличии).\
При посещении общеобразовательной организации и (или) очном взаимодействии с уполномоченными должностными лицами общеобразовательной организации родитель(и) (законный(ые) представитель(и) ребенка предъявляет(ют) оригиналы документов, указанных в абзацах 2-6 настоящего пункта, а поступающий - оригинал документа, удостоверяющего личность поступающего.')

@bot.message_handler(func=lambda message: message.text == 'Ребёнок')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Внеурочная деятельность')
    button2 = types.KeyboardButton('Физкультура')
    button3 = types.KeyboardButton('Тут интересно')
    markup.add(button1, button2, button3)
    bot.send_message(message.chat.id, '', reply_markup=markup)

    @bot.message_handler(func=lambda message: message.text == 'Физкультура')
    def main_menu(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        button1 = types.KeyboardButton('Секции')
        button2 = types.KeyboardButton('ГТО')
        markup.add(button1, button2)
        bot.send_message(message.chat.id, '', reply_markup=markup)

bot.infinity_polling()