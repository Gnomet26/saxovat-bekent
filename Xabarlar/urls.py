from django.urls import path
from .views import creat_message, read_all_messages

urlpatterns = [
    path('create/', creat_message),
    path('get_all_m/', read_all_messages),
]