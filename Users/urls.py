from django.urls import path
from .views import register, login, logout, get_statistika

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('logout/', logout),
    path('statistika/', get_statistika),
]