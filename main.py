# IDE + python (3.14)
# interpretator -> garbage collector
# compilator -> machine code ->

import telebot
from telebot import types
import os

bot = telebot.TeleBot(os.environ.get('TOKEN'))

prev_markup = []


@bot.message_handler(commands=['start'])
def start_msg(message):
    # remove_markup = types.ReplyKeyboardRemove()
    inline_markup = types.InlineKeyboardMarkup()
    inline_button = types.InlineKeyboardButton('Продолжить', callback_data='yes')
    inline_markup.add(inline_button)
    bot.send_message(message.chat.id, f'Здравствуйте! Давайте начнем работать', reply_markup=inline_markup)


@bot.callback_query_handler(func=lambda call: call.data == 'yes')
def yes_btn(call):
    bot.send_message(call.message.chat.id, 'Откройте меню кнопок слева или напишите "Главное меню"')


@bot.message_handler(commands=['menu'])
def main_menu(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        button1 = types.KeyboardButton('Родитель')
        button2 = types.KeyboardButton('Ребёнок')
        button3 = types.KeyboardButton('Режим')
        markup.add(button1, button2, button3)
        bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
        prev_markup.append(markup)





@bot.message_handler(func=lambda message: message.text == 'Главное меню')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Родитель')
    button2 = types.KeyboardButton('Ребёнок')
    button3 = types.KeyboardButton('Режим')
    markup.add(button1, button2, button3)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)



@bot.message_handler(func=lambda message: message.text == 'Родитель')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Приём в 1 класс')
    button2 = types.KeyboardButton('Питание')
    button3 = types.KeyboardButton('Экзамены')
    button4 = types.KeyboardButton('Назад')
    markup.add(button1, button2, button3, button4)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)


@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()




@bot.message_handler(func=lambda message: message.text == 'Приём в 1 класс')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Закреплённые территории')
    button2 = types.KeyboardButton('Кто может пойти в 1-ый класс?')
    button3 = types.KeyboardButton('Ответственные лица(1 класс)')
    button4 = types.KeyboardButton('Перечень документов(1 класс)')
    button5 = types.KeyboardButton('Заявление в 1 класс')
    button6 = types.KeyboardButton('Назад')
    markup.add(button1)
    markup.add(button2) 
    markup.add(button3)
    markup.add(button4)
    markup.add(button5)
    markup.add(button6)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)



@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()


@bot.message_handler(func=lambda message: message.text == 'Закреплённые территории')
def main_menu(message):
    document = open('Документы(проект)/1 класс/Закреплённые территории.docx', 'rb')
    bot.send_document(message.chat.id, document)

@bot.message_handler(func=lambda message: message.text == 'Кто может пойти в 1-ый класс?')
def main_menu(message):
    bot.send_message(message.chat.id, 'Прием обучающихся в 1 класс\nПорядок зачисления детей в первый класс в 2026-2027 учебном году регламентируется следующими документами:\n- Приказом Минпросвещения от 2 сентября 2020 года № 458 «Об утверждении Порядка приема на обучение по образовательным программам начального общего, основного общего и среднего общего образования»;\n-  ФЗ-273 от 2012 года «Об образовании в Российской Федерации». Последние изменения в порядок зачисления детей в первый класс внес Приказ Минпросвещения России от 30 августа 2023 г. № 642.\nКогда подавать заявление о зачислении ребенка в первый класс\nЗачисление в 1 класс в принимаются с 1 апреля по 5 сентября.\nПрием детей в 1 класс проходит в два этапа.\n1.	Первый этап – с 1 апреля 2025 года по 30 июня.\nНа этом этапе подают заявление те дети, которые проживают на закрепленной территории (в том же районе, в котором находится школа), а также льготники, обладающие преимущественным/первоочередным правом на зачисление в школу.\nВне очереди (в школы имеющие интернат) зачисляют детей сотрудников Следственного комитета, судей и работников прокуратуры. А дети военнослужащих, добровольцев, сотрудников Росгвардии, погибших в ходе СВО вне очереди в школу по месту жительства.\nВ первую очередь (в школу по месту жительства) зачисляют детей, имеющих первоочередную льготу.\nПреимущественное право на зачисление имеют дети полнородные и неполнородные братья и (или) сестры учатся в выбранной школе, проживают в одной семье и имеют общее место\
жительства, а также родитель (законный представитель) которых работает в выбранной школе.\nПрием документов для детей по прописке завершается 30 июня 2025 года. В течение 3 дней после завершения приема документов школа издаст приказ о зачислении.\n2.	Второй этап пройдет с 6 июля по 5 сентября 2025 года. На этом этапе заявление на зачисление в школу подают дети независимо от места их проживания. \nИнформацию о том, остались ли в школе свободные места после зачисления на первом этапе, образовательные учреждения должны опубликовать до 5 июля.\nНа втором этапе детей зачисляют на свободные места в порядке очередности, поэтому дата подачи заявления в этом случае имеет значение. Льготы при зачислении детей на втором этапе не действуют – все места распределяются строго по очереди без учета привилегий.')




                     
@bot.message_handler(func=lambda message: message.text == 'Ответственные лица(1 класс)')
def main_menu(message):
    bot.send_message(message.chat.id, 'Азарина Наталья Николаевна – классный руководитель 1 класса\nТатанова Светлана Анатольевна – заместитель директора по УВР\nЗырянова Юлия Александровна – секретарь\nЭлектронный адрес  школы   soshkhurmul@mail.ru\nТелефон/факс  школы   8(42146) 95-6-58')


@bot.message_handler(func=lambda message: message.text == 'Перечень документов(1 класс)')
def main_menu(message):
    bot.send_message(message.chat.id, 'п.26.Порядок приема на обучение по образовательным программам начального общего, основного общего и среднего общего образования Для приема родитель(и) (законный(ые) представитель(и) ребенка или поступающий представляют следующие документы:\n\n- копию документа, удостоверяющего личность родителя (законного представителя) ребенка или поступающего;\n\n- копию свидетельства о рождении ребенка или документа, подтверждающего родство заявителя;\n\n- копию свидетельства о рождении полнородных и неполнородных брата и (или) сестры (в случае использования права преимущественного приема на обучение по образовательным программам начального общего образования ребенка в государственную или муниципальную образовательную организацию, в которой обучаются его полнородные и неполнородные брат и (или) сестра);\n\n- копию документа, подтверждающего установление опеки или попечительства (при необходимости);\n\n- копию документа о регистрации ребенка или поступающего по месту жительства или по месту пребывания на закрепленной территории или справку о приеме документов для оформления регистрации по месту жительства (в случае приема на обучение ребенка или поступающего, проживающего на закрепленной территории);\n\n- копии документов, подтверждающих право внеочередного, первоочередного приема на обучение по основным общеобразовательным программам или преимущественного приема на обучение по образовательным программам основного общего и среднего общего образования, интегрированным с дополнительными общеразвивающими программами, имеющими целью подготовку несовершеннолетних граждан к военной или иной государственной службе, в том числе к государственной службе российского казачества;\n\n- копию заключения психолого-медико-педагогической комиссии (при наличии).\n\nПри посещении общеобразовательной организации и (или) очном взаимодействии с уполномоченными должностными лицами общеобразовательной организации родитель(и) (законный(ые) представитель(и) ребенка предъявляет(ют) оригиналы документов, указанных в абзацах 2-6 настоящего пункта, а поступающий - оригинал документа, удостоверяющего личность поступающего.')



@bot.message_handler(func=lambda message: message.text == 'Заявление в 1 класс')
def main_menu(message):
    document = open('Документы(проект)/1 класс/Заявление в 1 класс.docx', 'rb')
    bot.send_document(message.chat.id, document)




@bot.message_handler(func=lambda message: message.text == 'Питание')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Ответственные лица(Питание)')
    button2 = types.KeyboardButton('Общая информация')
    button3 = types.KeyboardButton('Перечень документов(Питание)')
    button4 = types.KeyboardButton('Льготные категории питания')
    button5 = types.KeyboardButton('Заявление ОВЗ')
    button6 = types.KeyboardButton('Заявление многодетных семей')
    button7 = types.KeyboardButton('Перспективное базовое 10-дневное меню')
    button8 = types.KeyboardButton('Назад')
    markup.add(button1)
    markup.add(button2) 
    markup.add(button3)
    markup.add(button4)
    markup.add(button5)
    markup.add(button6)
    markup.add(button7)
    markup.add(button8)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)

@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()



@bot.message_handler(func=lambda message: message.text == 'Ответственные лица(Питание)')
def main_menu(message):
    bot.send_message(message.chat.id, 'Ответственными за организацию питания являются руководитель образовательной организации, работники пищеблока и другие сотрудники, назначенные приказом руководителя\n\nДиректор школы Зырянова Нина Михайловна\n\nОтветственный за питание Сибрина Анна Евгеньевна\n\nТелефон 84214695658')



@bot.message_handler(func=lambda message: message.text == 'Общая информация')
def main_menu(message):
    bot.send_message(message.chat.id, 'Организация питания в школе — обязанность образовательных учреждений, закреплённая в статье 37 Федерального закона №273 «Об образовании в Российской Федерации». Цель — обеспечить ученикам здоровую, безопасную и сбалансированную пищу в достаточном количестве.\n\nМБОУ СОШ п. Хурмули самостоятельно организовывает питание\n\nНормативные требования\n\nСанПиН 2.3/2.4.3590-20 «Санитарно-эпидемиологические требования к организации общественного питания населения». В документе перечислены требования к питанию детей: как составлять меню, какими продуктами можно, а какими нельзя кормить ребёнка, как эти продукты производить, хранить, перевозить и готовить, как контролировать качество блюд.\n\nМР 2.4.0179-20 «2.4. Гигиена детей и подростков. Рекомендации по организации питания обучающихся общеобразовательных организаций».\n\nМР 2.4.0180-20 «Родительский контроль за организацией горячего питания детей в общеобразовательных организациях».\n\nМеню\n\nНекоторые правила составления меню для школьного питания:\n\nРазнообразие — в меню не допускается повторение одних и тех же блюд в течение одного дня или двух последующих дней.\n\nУчёт сезонности продуктов и потребностей различных возрастных групп обучающихся.\n\nДля учеников, нуждающихся в лечебном питании, разрабатывается отдельное меню в соответствии с утверждённым набором продуктов для их здоровья.\n\nЗавтрак должен составлять 20–25% от суточной нормы калорий и включать горячее блюдо и напиток. Рекомендуется добавлять ягоды, фрукты и овощи.\n\nОбед должен составлять 30–35% от суточной нормы калорий и включать закуску (салат или свежие овощи), горячее первое и второе блюда, а также напиток. Свежие фрукты и ягоды также должны быть частью обеда — их рекомендуется выдавать поштучно.\n\nИнформация о питании детей, включая актуальное меню, размещается в обеденном зале, на информационных стендах и на сайте образовательного учреждения\n\nРежим\n\nНекоторые требования к режиму питания учащихся в школе:\n\nПродолжительность перемены для приёма пищи — не менее 20 минут.\n\nИнтервалы между приёмами пищи рекомендуется делать не менее 2–3 часов и не более 4–5 часов.\n\nДля учеников первой смены завтрак получают во вторую или третью перемену.\n\nУчащиеся во вторую смену обеспечиваются обедом, при этом нельзя заменять обед завтраком.\n\nИз школьного питания исключаются фастфуд (бургеры, картофель фри, чипсы), сладкие газированные напитки, конфеты и шоколадные батончики, полуфабрикаты с высоким содержанием жиров и консервантов, излишне солёные и острые блюда.\n\nКонтроль\n\nЗа организацией питания в школе осуществляют, например:\n\nПроизводственный контроль — проверка оформления сопроводительной документации, маркировки продуктов, поточности приготовления продуктов, качества мытья и дезинфекции посуды.\n\nАдминистративный контроль — осуществляется директором школы или заместителем директора в рамках полномочий, согласно утверждённому плану контроля.\n\nРодительский контроль — родители могут участвовать в комиссии образовательной организации по контролю за питанием, оценивать соответствие реализуемых блюд утверждённому меню, санитарно-техническое содержание обеденного зала и другие аспекты.\n\nОтветственными за организацию питания являются руководитель образовательной организации, работники пищеблока и другие сотрудники, назначенные приказом руководителя')








@bot.message_handler(func=lambda message: message.text == 'Перечень документов(Питание)')
def main_menu(message):
    bot.send_message(message.chat.id, 'Льготные категории питания\n\nБесплатным завтраком обеспечиваются:\n\nВ заявительном порядке бесплатным завтраком обеспечиваются:\n\n\n\n- Учащиеся из многодетных семей\n\nЗаявление\n\nСвидетельство о рождении или паспорт (обучающегося)\n\nПаспорт законного представителя\n\nДокументы, подтверждающие право заявителя представлять интересы обучающегося\n\nУдостоверение многодетной семьи\n\nСНИЛС\n\nСогласие на обработку персональных данных\n\n\n\n- Учащиеся из малообеспеченных семей\n\nЗаявление\n\nСвидетельство о рождении или паспорт (обучающегося)\n\nПаспорт законного представителя\n\nДокументы, подтверждающие право заявителя представлять интересы обучающегося\n\nСправка о признании семьи малоимущей\n\nСНИЛС\n\nСогласие на обработку персональных данных\n\n\n\n- Учащиеся из семей, лиц участвующих в специальной военной операции\n\nЗаявление\n\nСвидетельство о рождении или паспорт (обучающегося)\n\nПаспорт законного представителя\n\nДокументы, подтверждающие право заявителя представлять интересы обучающегося\n\nСправка из воинской части (воинского комиссариата), подтверждающая участие гражданина в СВО\n\nСНИЛС\n\nСогласие на обработку персональных данных\n\n\n\n\n\nБесплатным завтраком и обедом в заявительном порядке обеспечиваются:\n\n- Дети-инвалиды, не имеющие статус детей с ограниченными возможностями здоровья\n\nЗаявление\n\nСвидетельство о рождении или паспорт (обучающегося)\n\nПаспорт законного представителя\n\nДокументы, подтверждающие право заявителя представлять интересы обучающегося\n\nЗаключения \n\n- медико-социальной экспертизы (МСЭ)\n\nСНИЛС\n\nСогласие на обработку персональных данных\n\n\n\n- Обучающиеся с ограниченными возможностями здоровья\n\nЗаявление\n\nСвидетельство о рождении или паспорт (обучающегося)\n\nПаспорт законного представителя\n\nДокументы, подтверждающие право заявителя представлять интересы обучающегося\n\nЗаключения \n\n- медико-социальной экспертизы (МСЭ)\n\n- психолого-медико-педагогической комиссии (ПМПК) (при наличии)\n\nСНИЛС\n\nСогласие на обработку персональных данных')



@bot.message_handler(func=lambda message: message.text == 'Льготные категории питания')
def main_menu(message):
    bot.send_message(message.chat.id, 'Льготные категории питания\n\nБесплатным завтраком обеспечиваются:\n\n- Учащиеся начальных классов;\n\nВ заявительном порядке бесплатным завтраком обеспечиваются:\n\n- Учащиеся из многодетных семей\n\n- Учащиеся из малообеспеченных семей\n\n- Учащиеся из семей, лиц участвующих в специальной военной\n\n\n\nБесплатным завтраком и обедом в заявительном порядке обеспечиваются:\n\n- Дети-инвалиды, не имеющие статус детей с ограниченными возможностями здоровья\n\n- Обучающиеся с ограниченными возможностями здоровья')





@bot.message_handler(func=lambda message: message.text == 'Заявление ОВЗ')
def main_menu(message):
    document = open('Документы(проект)/Питание/Заявление ОВЗ.docx', 'rb')
    bot.send_document(message.chat.id, document)



@bot.message_handler(func=lambda message: message.text == 'Заявление многодетных семей')
def main_menu(message):
    document = open('Документы(проект)/Питание/Заявление многодетных семей.docx', 'rb')
    bot.send_document(message.chat.id, document)





@bot.message_handler(func=lambda message: message.text == 'Перспективное базовое 10-дневное меню')
def main_menu(message):
    document = open('Документы(проект)/Питание/Перспективное базовое 10-дневное меню.pdf', 'rb')
    bot.send_document(message.chat.id, document)




@bot.message_handler(func=lambda message: message.text == 'Экзамены')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('9 класс')
    button2 = types.KeyboardButton('11 класс')
    button3 = types.KeyboardButton('Назад')
    markup.add(button1, button2, button3)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)

@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()




@bot.message_handler(func=lambda message: message.text == '9 класс')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Заявление об участии в итоговом собеседовании')
    button2 = types.KeyboardButton('Заявление об участии в ОГЭ')
    button3 = types.KeyboardButton('Информация родителям об итоговом собеседовании для учащихся 9 класса')
    button4 = types.KeyboardButton('Образец бланка итогового собеседования')
    button5 = types.KeyboardButton('Памятка о правилах проведения основного государственного экзамена(ОГЭ)')
    button6 = types.KeyboardButton('Назад')
    markup.add(button1)
    markup.add(button2) 
    markup.add(button3)
    markup.add(button4)
    markup.add(button5)
    markup.add(button6)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)

@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()


@bot.message_handler(func=lambda message: message.text == 'Заявление об участии в итоговом собеседовании')
def main_menu(message):
    document = open('Документы(проект)/9 класс/Заявление об участии в итоговом собеседовании.pdf', 'rb')
    bot.send_document(message.chat.id, document)


@bot.message_handler(func=lambda message: message.text == 'Заявление об участии в ОГЭ')
def main_menu(message):
    document = open('Документы(проект)/9 класс/Заявление об участии в ОГЭ.docx', 'rb')
    bot.send_document(message.chat.id, document)



@bot.message_handler(func=lambda message: message.text == 'Информация родителям об итоговом собеседовании для учащихся 9 класса')
def main_menu(message):
    document = open('Документы(проект)/9 класс/Информация родителям об итоговом собеседовании для учащихся 9 класса.pdf', 'rb')
    bot.send_document(message.chat.id, document)




@bot.message_handler(func=lambda message: message.text == 'Образец бланка итогового собеседования')
def main_menu(message):
    document = open('Документы(проект)/9 класс/Образец бланка итогового собеседования.pdf', 'rb')
    bot.send_document(message.chat.id, document)




@bot.message_handler(func=lambda message: message.text == 'Памятка о правилах проведения основного государственного экзамена(ОГЭ)')
def main_menu(message):
    document = open('Документы(проект)/9 класс/Памятка о правилах проведения основного государственного экзамена(ОГЭ).pdf', 'rb')
    bot.send_document(message.chat.id, document)





@bot.message_handler(func=lambda message: message.text == '11 класс')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Заявление  на  участие в  ЕГЭ')
    button2 = types.KeyboardButton('Заявление на участие в итоговом сочинении')
    button3 = types.KeyboardButton('Памятка о правилах проведения единого государственного экзамена (ЕГЭ)')
    button4 = types.KeyboardButton('Назад')
    markup.add(button1)
    markup.add(button2) 
    markup.add(button3)
    markup.add(button4)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)



@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()



@bot.message_handler(func=lambda message: message.text == 'Заявление  на  участие в  ЕГЭ')
def main_menu(message):
    document = open('Документы(проект)/11 класс/Заявление  на  участие в  ЕГЭ.docx', 'rb')
    bot.send_document(message.chat.id, document)




@bot.message_handler(func=lambda message: message.text == 'Заявление на участие в итоговом сочинении')
def main_menu(message):
    document = open('Документы(проект)/11 класс/Заявление на участие в итоговом сочинении..pdf', 'rb')
    bot.send_document(message.chat.id, document)



@bot.message_handler(func=lambda message: message.text == 'Памятка о правилах проведения единого государственного экзамена (ЕГЭ)')
def main_menu(message):
    document = open('Документы(проект)/11 класс/Памятка о правилах проведения единого государственного экзамена (ЕГЭ).pdf', 'rb')
    bot.send_document(message.chat.id, document)



@bot.message_handler(func=lambda message: message.text == 'Ребёнок')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Внеурочная деятельность')
    button2 = types.KeyboardButton('Физкультура')
    button3 = types.KeyboardButton('Тут интересно')
    button4 = types.KeyboardButton('Назад')
    markup.add(button1, button2, button3)
    markup.add(button4)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)

@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()

    
    
    @bot.message_handler(func=lambda message: message.text == 'Физкультура')
    def main_menu(message):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        button1 = types.KeyboardButton('Секции')
        button2 = types.KeyboardButton('ГТО')
        button3 = types.KeyboardButton('Назад')
        markup.add(button1, button2, button3)
        bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
        prev_markup.append(markup)

@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()



@bot.message_handler(func=lambda message: message.text == 'Режим')
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button1 = types.KeyboardButton('Расписание уроков 1-4 класс')
    button2 = types.KeyboardButton('Расписание уроков 5-11 класс')
    button3 = types.KeyboardButton('Расписание работы спортивных секций')
    button4 = types.KeyboardButton('Расписание звонков')
    button5 = types.KeyboardButton('График питания в столовой')
    button6 = types.KeyboardButton('Назад')
    markup.add(button1)
    markup.add(button2) 
    markup.add(button3)
    markup.add(button4)
    markup.add(button5)
    markup.add(button6)
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=markup)
    prev_markup.append(markup)


@bot.message_handler(func=lambda message: message.text == 'Назад')
def back_menu(message):
    bot.send_message(message.chat.id, 'Обратите внимание на кнопки', reply_markup=prev_markup[-2])
    prev_markup.pop()



@bot.message_handler(func=lambda message: message.text == 'Расписание уроков 1-4 класс')
def main_menu(message):
    document = open('Документы(проект)/Режим/Расписание уроков 1-4 класс.pdf', 'rb')
    bot.send_document(message.chat.id, document)

@bot.message_handler(func=lambda message: message.text == 'Расписание уроков 5-11 класс')
def main_menu(message):
    document = open('Документы(проект)/Режим/Расписание уроков 5-11 класс.pdf', 'rb')
    bot.send_document(message.chat.id, document)


@bot.message_handler(func=lambda message: message.text == 'Расписание работы спортивных секций')
def main_menu(message):
    document = open('Документы(проект)/Режим/Расписание работы спортивных секций.pdf', 'rb')
    bot.send_document(message.chat.id, document)


@bot.message_handler(func=lambda message: message.text == 'Расписание уроков 1-4 класс')
def main_menu(message):
    document = open('Документы(проект)/Режим/Расписание уроков 1-4 класс.pdf', 'rb')
    bot.send_document(message.chat.id, document)


@bot.message_handler(func=lambda message: message.text == 'Расписание звонков')
def main_menu(message):
    document = open('Документы(проект)/Режим/Расписание звонков.pdf', 'rb')
    bot.send_document(message.chat.id, document)


@bot.message_handler(func=lambda message: message.text == 'График питания в столовой')
def main_menu(message):
    document = open('Документы(проект)/Режим/График питания в столовой.pdf', 'rb')
    bot.send_document(message.chat.id, document)

bot.infinity_polling()