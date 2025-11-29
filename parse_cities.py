import requests
from bs4 import BeautifulSoup
import sqlite3
import matplotlib.pyplot as plt
import matplotlib 
matplotlib.use('Qt5Agg')



def get_cities():
    cities = {}
    silk = "https://time-in.ru/coordinates/russia?ysclid=mik5fd7vb1688893885"
    response = requests.get(silk)
    response_text = response.text
    soup = BeautifulSoup(response_text, "html.parser")
    
    ul = soup.find('ul', class_='coordinates-items')
    for li in ul.find_all('li'):
        city = li.a.text.strip()
        lat, lon = li.div.text.strip().split(",")
        cities[city.lower()] = [lat,lon]
    return cities
        