from django.urls import path
from astroapp import views

urlpatterns =[
    path('home/',views.home_view,name='home'),
    path('horoscope/',views.horoscope_view,name='horoscope'),
]