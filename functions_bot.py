from countryinfo import CountryInfo
from datetime import datetime
import requests


def country_info(name):
    country = CountryInfo(name)

    return f'''Country: {country.name().capitalize()}
Capital: {country.capital()}
Population: {country.population()}
Area: {country.area()}
Region: {country.region()}
Subregion: {country.subregion()}
Border countries: {', '.join(country.borders())}
Reference to Wikipedia: {country.wiki()}'''


def weather_info(name):
    parameters = {
        'appId': 'f390800e883c305950c28da814ba1ab4',
        'units': 'metric',
        'lang': 'en',
        'q': name
    }

    weather = requests.get('https://api.openweathermap.org/data/2.5/weather', params=parameters).json()

    name = weather['name']
    temp = weather['main']['temp']
    description = weather['weather'][0]['description'].capitalize()
    timezone = weather['timezone']
    sunrise = datetime.utcfromtimestamp(weather['sys']['sunrise'] + timezone).strftime('%H:%M:%S  %d.%m.%Y')
    sunset = datetime.utcfromtimestamp(weather['sys']['sunset'] + timezone).strftime('%H:%M:%S  %d.%m.%Y')
    wind_speed = weather['wind']['speed']

    return f'''City: {name}
Temperature: {temp}
Description: {description}
Timezone: {timezone}
Sunrise: {sunrise}
Sunset: {sunset}
Wind speed: {wind_speed}'''
