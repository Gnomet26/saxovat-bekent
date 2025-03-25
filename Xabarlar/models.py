from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

user = get_user_model()

class XabarManager(models.Manager):
    def create(self, **kwargs):
        xabar = self.model(**kwargs)
        xabar.save(using = self._db)
        return xabar

class Xabar(models.Model):
    
    author = models.ForeignKey(to=user, on_delete=models.CASCADE)
    ism = models.CharField(max_length=20)
    familya = models.CharField(max_length=20)

    xabar_matn = models.TextField(blank=True, null=True)
    javob_matn = models.TextField(blank=True, null=True)

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now, blank=True)

    objects = XabarManager()

    def save(self, *args, **kwargs):
        if self.javob_matn:
            self.is_read = True
        
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.author}"