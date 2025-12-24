from django.shortcuts import render
import datetime
import random
# Create your views here.

def home_view(request):
    return render(request,'home.html')

def horoscope_view(request):
    hr = datetime.datetime.now().time().hour
    if hr < 12:
        msg = 'morning'
    elif hr <16:
        msg = 'Afternoon'
    elif hr<21:
        msg = 'Evening'
    else:
        msg = 'Night'
    
    list1 = [
        'Golden days ahead',
        'Very soon you will get a job',
        'Spray water to reduce AQI',
        'Watch reels before sleep',
        'Sleep more even in the class',
        'Better to smoke in home instead going outside',
        'Avoid water drink rum'
    ]

    name_list = ['Akash','Yash','Nitiesh','Rupesh','summit','Hemant']
    candidate_list = ['shradha','Nora','samantha','Tamana','Kiara','Ananya','sunny']

    s = random.choice(list1)
    name = random.choice(name_list)
    candidate = random.choice(candidate_list)

    my_dict ={
        'wish':msg,
        'message':s,
        'name':name,
        'candidate':candidate
    } 

    return render(request,'horoscope.html',my_dict)