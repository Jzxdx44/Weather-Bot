import telebot 
from parse_weather import parse
from telebot import types
from parse_cities import get_cities


bot = telebot.TeleBot('8536821209:AAGqnAJBnSoTa4RTG3GPo87XyQBZyKUFGXs')

mils = {
    'москва':[55.75581741, 37.61764526],
    'волгоград':[48.707068, 44.516979],
    'санкт-петербург':[59.93867493, 30.31449318],
    'воронеж':[51.66078186, 39.20029449],
    'краснодар':[45.04, 38.98],
    'самара':[53.2, 50.15],
    'пермь':[58.01, 56.25],
    'новосибирск':[55.04, 82.93],
    'нижний новгород':[56.33, 44],
    'красноярск':[56.02, 92.87],
    'ростов-на-дону':[47.23, 39.72],
    'казань':[55.79, 49.12],
    'уфа':[54.74, 55.97],
    'челябинск':[55.15, 61.43],
    'омск':[54.99, 73.37]
}

cities = get_cities()

@bot.message_handler(commands=['start'])  
def send_welcome(message):  
    # keyboard = InlineKeyboardMarkup()
    # mil_btn = InlineKeyboardButton(mil, callback_data= mil)
    keyboard = types.InlineKeyboardMarkup()
    for mil in mils:
        btn_mil = types.InlineKeyboardButton(text = mil, callback_data = mil)
        keyboard.add(btn_mil)
    btn_more = types.InlineKeyboardButton(text = 'все города', callback_data = 'all_cities')
    keyboard.add(btn_more)
    bot.send_message(message.chat.id,"Привет! Я ваш бот-метеоролог. Погоду какого города хотите узнать?",reply_markup= keyboard)
    # bot.register_next_step_handler(message, proch_gorod)
    
    
def proch_gorod(message):
    keyboard = types.InlineKeyboardMarkup()
    for city in cities:
        btn_city = types.InlineKeyboardButton(text = city, callback_data=city)
        keyboard.add(btn_city)
        
    
@bot.callback_query_handler(func=lambda call:True)
def handler(call):
    city = call.data
    message = call.message
    if city == 'all_cities':
        keyboard = types.InlineKeyboardMarkup()
        for city in cities:
            if city not in mils:
                keyboard.add(types.InlineKeyboardButton(text = city, callback_data= city))
        city = ''
        bot.send_message(message.chat.id, '+', reply_markup=keyboard)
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