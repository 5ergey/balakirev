from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render

# Create your views here.
def index(request) -> HttpResponse:
    return HttpResponse("Страница приложеня women.")


def categories(request, cat_id) -> HttpResponse:
    return HttpResponse(f"<h1>Статьи по категориям</h1><p>id: {cat_id}</p>")

def categories_by_slug(request, cat_slug) -> HttpResponse:
    return HttpResponse(f'<h1>Статьи по категориям</h1><p>slug: {cat_slug}</p>')

def about(request) -> HttpResponse:
    return HttpResponse("О сайте")




def page_not_found(request, exception) -> HttpResponseNotFound:
    return HttpResponseNotFound("Страница не найдена")