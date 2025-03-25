from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class CustomUserManager(BaseUserManager):
    
    def create(self, **kwargs):
        password = kwargs.pop("password")
        user = self.model(**kwargs)
        user.set_password(password)
        user.save(using = self._db)
        return user
    
    def create_superuser(self, **kwargs):
        kwargs.setdefault("is_staff", True)
        kwargs.setdefault("is_superuser", True)
        kwargs.setdefault("is_active", True)
        return self.create(**kwargs)

class CustomUser(AbstractBaseUser, PermissionsMixin):

    ism = models.CharField(max_length=20)
    familya = models.CharField(max_length=20)
    tel_raqam = models.CharField(max_length=20, unique=True)
    passport_id = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(default=timezone.now)

    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_create_content = models.BooleanField(default=False)
    is_active = models.BooleanField()

    objects = CustomUserManager()

    USERNAME_FIELD = 'passport_id'
    REQUIRED_FIELDS = ['ism', 'familya', 'tel_raqam']

    def __str__(self):
        return self.passport_id