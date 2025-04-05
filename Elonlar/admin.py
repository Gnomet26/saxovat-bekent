from django.contrib import admin
from .models import Elon


class CustomElonPanel(admin.ModelAdmin):
    list_display = ('passport_id' ,'ism', 'familya', 'tel_raqam','is_verified', 'created_at')
    list_filter = ['is_verified',]
    ordering = ('familya','ism')
    search_fields = ('passport_id', 'tel_raqam', 'ism', 'familya', 'karta_raqam')

    list_per_page = 20

admin.site.register(Elon, CustomElonPanel)
