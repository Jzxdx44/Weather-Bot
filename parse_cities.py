import requests
from bs4 import BeautifulSoup
import sqlite3
import matplotlib.pyplot as plt
import matplotlib 
matplotlib.use('Qt5Agg')



def get_cities():
    cities = {}
    silk = "https://cooord.ru"
    response = requests.get(silk)
    response_text = response.text
    soup = BeautifulSoup(response_text, "html.parser")
    
    section = soup.find('section', class_='mb-16')
    for a in section.find_all('a'):
        span = a.find('span', class_='font-bold text-lg')
        city = span.text
        lat, lon = a.find('p', class_="text-gray-600").text.split(',')
        # print(city)
        lat = float(lat[:-6])
        lon = float(lon[:-6])
        # print(lat[:-6],lon[:-6])
        cities[city.lower()] = [lat,lon]
    return cities