import telebot 
from parse_weather import parse
from telebot import types
from parse_cities import get_cities


bot = telebot.TeleBot('8536821209:AAGqnAJBnSoTa4RTG3GPo87XyQBZyKUFGXs')

# cities = {
#     'москва':[55.75581741, 37.61764526],
#     'волгоград':[48.707068, 44.516979],
#     'санкт-петербург':[59.93867493, 30.31449318],
#     'воронеж':[51.66078186, 39.20029449]
# }

cities = get_cities()

@bot.message_handler(commands=['start'])  
def send_welcome(message):  
    keyboard = types.InlineKeyboardMarkup()
    for city in cities:
        btn_city = types.InlineKeyboardButton(text = city, callback_data=city)
        keyboard.add(btn_city)
    bot.send_message(message.chat.id, "Привет! Я ваш новый бот. Погоду какого города хотите узнать?",reply_markup= keyboard)
    
@bot.callback_query_handler(func=lambda call:True)
def handler(call):
    city = call.data
    print(city)
    message = call.message
    print(message.chat.username)
    if city in cities:
        lat = cities[city][0]
        lon = cities[city][1]
        temps,hours = parse(lat, lon)
        bot.send_photo(message.chat.id, open('weather.jpg', 'rb'))
        
        s = '' 
        for h,t in zip(hours, temps):
            s += f'{h}:{t} '
        bot.send_message(message.chat.id, s)
        srtemp = sum(temps)/len(temps)
        bot.send_message(message.chat.id, f'средняя температура равна:{round(srtemp, 2)}')
        # bot.send_photo(message.chat.id, open('weather_bar.jpg', 'rb'))
        keyboard = types.InlineKeyboardMarkup()
        for city in cities:
            btn_city = types.InlineKeyboardButton(text = city, callback_data=city)
            keyboard.add(btn_city)
        bot.send_message(message.chat.id, 'выберите город', reply_markup=keyboard)

# Обработчик текстовых сообщений  
@bot.message_handler(func=lambda message: True)  
def city_handler(message):  
    city = message.text.lower()
































# Запуск бота  
bot.polling()