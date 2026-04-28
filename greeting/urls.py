from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('all-greetings/', views.all_greetings, name='all_greetings'),
]