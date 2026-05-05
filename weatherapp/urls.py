from django.urls import path
from django.shortcuts import render
from . import views


def search_page(request):
    return render(request, 'search.html')


urlpatterns = [
    path('', views.home, name='home'),
    path('search/', search_page, name='search'),
]
