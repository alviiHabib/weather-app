from django.shortcuts import render
from django.contrib import messages
import datetime
import requests

DEFAULT_IMAGE_URL = 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600'


def home(request):
    city = request.POST.get('city', 'dhaka')

    api_key = '1f29500a118b02b986eba8ba46e2a35f'
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}'
    params = {'units': 'metric'}

    try:
        data = requests.get(url, params=params, timeout=10).json()

        # OpenWeather returns an error payload with cod/message for invalid city names.
        if str(data.get('cod')) != '200':
            raise ValueError(data.get('message', 'Weather data unavailable'))

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(
            request,
            'index.html',
            {
                'description': description,
                'icon': icon,
                'temp': temp,
                'day': day,
                'city': city,
                'image_url': DEFAULT_IMAGE_URL,
                'exception_occurred': False,
            },
        )
    except Exception:
        messages.error(request, 'Entered data is not available from API')
        day = datetime.date.today()
        return render(
            request,
            'index.html',
            {
                'description': 'clear sky',
                'icon': '01d',
                'temp': 25,
                'day': day,
                'city': 'Dhaka',
                'image_url': DEFAULT_IMAGE_URL,
                'exception_occurred': True,
            },
        )

