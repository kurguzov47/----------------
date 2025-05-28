from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    context = {
        "title":"home - Главная",
        "content" :"Магазин мебели HOME"
    }
    return render(request,"main/ind.html",context)

def about(request):
    context = {
        "title":"home - О нас",
        "content" :"О нас",
        "text_on_page" : "Текст о нас"
    }
    return render(request,"main/about.html",context)
