import requests
from bs4 import BeautifulSoup
import sqlite3
import matplotlib.pyplot as plt
import matplotlib 
matplotlib.use('Qt5Agg')

def parse(lat, lon):

    url = f'https://yandex.ru/pogoda/ru?lat={lat}&lon={lon}'

    response = requests.get(url)
    response_text = response.text

    soup = BeautifulSoup(response_text, "html.parser")

    temps = []
    hours = []

    for li in soup.find_all('li', class_='AppHourlyItem_container__aqC1z'):
        try:
            # time_hour = int(li.find("time", class_="AppHourlyItem_time__515ZC").text[:-3])
            time_hour = li.find("time", class_="AppHourlyItem_time__515ZC").text[:2]
            temp = int(li.find('p', class_="AppHourlyItem_main__HNbqX").text[:-1].replace('−', '-'))
            print(time_hour,temp)
            temps.append(temp)
            hours.append(time_hour)
        except Exception as e:
            print(e)
    
    plt.figure(figsize=(4, 3))
    plt.xlabel('час')
    plt.legend()
    plt.ylabel('темп.')
    plt.plot(hours[:24],temps[:24], color='green',linewidth=3)
    plt.xticks(rotation=90)
    plt.savefig('weather.jpg')



    # plt.figure(figsize=(4, 3))
    # plt.bar(hours[:24], temps[:24])
    # plt.savefig('weather_bar.jpg')
    return temps, hours

