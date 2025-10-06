from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cats/<int:cat_id>/', views.categories, name='categories'),
    path('cats/<slug:cat_slug>/', views.categories_by_slug, name='categories_by_slug'),
    path('about/', views.about, name='about'),
]

