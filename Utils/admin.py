from django.contrib import admin
from .models import UtilData

class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('ism', 'familya','tel_raqam', 'karta_raqam')


admin.site.register(UtilData, CustomUserAdmin)
