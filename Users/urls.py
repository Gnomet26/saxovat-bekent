from django.urls import path
from .views import register, login, logout, get_statistika, get_me

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('logout/', logout),
    path('statistika/', get_statistika),
    path('get_me/', get_me)
]