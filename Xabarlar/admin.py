from django.contrib import admin
from .models import Xabar

class CustomAdminPanel(admin.ModelAdmin):

    admin.site.site_header = "💸 Saxovat admin 💸"


    list_display = ('author', 'ism', 'familya', 'is_read', 'created_at')
    list_filter = ['is_read', ]
    ordering = ('familya','ism')
    search_fields = ('ism', 'familya', 'author')

    list_per_page = 20

admin.site.register(Xabar, CustomAdminPanel)