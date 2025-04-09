from django.urls import path
from .views import elon_create, elon_get_me, elon_get_all, is_verified_me

urlpatterns = [
    path('create/', elon_create),
    path('get_me/', elon_get_me),
    path('all/', elon_get_all),
    path('is_verified_me/',is_verified_me),
]

