import requests
from bs4 import BeautifulSoup
import sqlite3
import matplotlib.pyplot as plt
import matplotlib 
matplotlib.use('Qt5Agg')

def parse_week(lat, lon):

    url = f'https://yandex.ru/pogoda/ru/details?&lat={lat}&lon={lon}'

    response = requests.get(url)
    response_text = response.text

    soup = BeautifulSoup(response_text, "html.parser")


    for li in soup.find_all('li', class_="AppForecastDay_dayCard__rIRAn AppForecast_container__day__b3xlV"):
        for div in li.find_all('div', class_="AppForecastDayPart_value__9pxTD AppForecastDayPart_center__esSb6 AppForecastDayPart_showNarrow__fTNAB"):
            if "°" in div.text:
                print(div.text)
        
        # print(li)
        break

parse_week(lat=56.3,lon=38.1)