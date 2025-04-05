from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):

    admin.site.site_header = "💸 Saxovat admin 💸"

    list_display = ('passport_id', 'ism', 'familya', 'is_active', 'is_create_content','created_at')
    list_filter = ['is_active']
    ordering = ('familya','ism')
    search_fields = ('passport_id', 'tel_raqam', 'ism', 'familya')

    fieldsets = (
        ('Foydalanuvchi ma’lumotlari', {'fields': ('created_at', 'ism', 'familya', 'tel_raqam', 'passport_id', 'password','is_create_content')}),
        ('Ruxsatlar', {'fields': ('is_active',)}),
    )

    add_fieldsets = (
        ('Yangi foydalanuvchi qo‘shish', {
            'classes': ('wide',),
            'fields': ('ism', 'familya', 'tel_raqam', 'passport_id','password1', 'password2','is_create_content', 'is_active','is_staff', 'is_superuser'),
        }),
    )

    def save_model(self, request, obj, form, change):

        if form.cleaned_data.get("password") and not obj.password.startswith("pbkdf2_sha256$"):
            obj.set_password(form.cleaned_data["password"])
        obj.save()

    list_per_page = 20

admin.site.register(CustomUser, CustomUserAdmin)
