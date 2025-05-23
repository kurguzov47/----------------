from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    context = {
        "title":"home",
        "context":"Главная страница магазина - Home",
        "list": ["first","second"],
        "dict": {"first":1},
        "is_auten": False
    }
    return render(request,"main/ind.html",context)

def about(request):
    return HttpResponse('Обо мне')
