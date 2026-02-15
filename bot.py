import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import token
from logic import *
bot = telebot.TeleBot(token)
def gen_markup_for_text():
        markup = InlineKeyboardMarkup()
        markup.row_width = 1
        markup.add(InlineKeyboardButton('Перевести сообщение на английский', callback_data='to_en'),
                   InlineKeyboardButton('Перевести сообщение на французский', callback_data='to_fr'),
                   InlineKeyboardButton('Перевести сообщение на немецкий', callback_data='to_de'))
        return markup

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    obj = TextAnalysis.memory[call.from_user.username][-1]
    if call.data == "to_en":
        bot.send_message(call.message.chat.id, obj.translation_en)
    elif call.data == "to_fr":
        bot.send_message(call.message.chat.id,  obj.translation_fr)
    elif call.data == "to_de":
        bot.send_message(call.message.chat.id,  obj.translation_de)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # Дополнительное задание
    TextAnalysis(message.text, message.from_user.username)
    bot.send_message(message.chat.id, "Я получил твое сообщение! Что ты хочешь с ним сделать?", reply_markup=gen_markup_for_text())
bot.infinity_polling(none_stop=True)