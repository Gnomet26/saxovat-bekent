from django.urls import path
from .views import elon_create, elon_get_me, elon_get_all

urlpatterns = [
    path('create/', elon_create),
    path('get_me/', elon_get_me),
    path('all/', elon_get_all),
]

