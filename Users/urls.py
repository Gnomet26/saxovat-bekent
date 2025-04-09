from django.urls import path
from .views import register, login, logout, get_statistika, is_create_content

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('logout/', logout),
    path('statistika/', get_statistika),
    path('is_create_content/', is_create_content)
]