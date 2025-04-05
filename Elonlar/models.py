from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model

CustomUser = get_user_model()

class ElonManager(models.Manager):

    def create(self, **kwargs):
        elon = self.model(**kwargs)
        elon.save(using = self._db)
        return elon

class Elon(models.Model):

    author = models.ForeignKey(CustomUser, on_delete= models.CASCADE)
    elon_matni = models.TextField()
    rasm_1 = models.ImageField(upload_to='elon_images/',blank=True, null=True)
    rasm_2 = models.ImageField(upload_to='elon_images/',blank=True, null=True)

    rasm_3 = models.ImageField(upload_to='elon_images/',blank=True, null=True)
    rasm_4 = models.ImageField(upload_to='elon_images/',blank=True, null=True)

    passport_old_rasm = models.ImageField(upload_to='passport_old_rasm/')
    passport_orqa_rasm = models.ImageField(upload_to='passport_orqa_rasm/')
    guvohnoma_rasm = models.ImageField(upload_to='guvohnoma_rasm/')
    karta_raqam = models.CharField(max_length=20)
    shaxar = models.TextField()
    tuman = models.TextField()

    ism = models.CharField(max_length=20)
    familya = models.CharField(max_length=20)
    tel_raqam = models.CharField(max_length=20)
    passport_id = models.CharField(max_length=20)

    created_at = models.DateTimeField(default=timezone.now)
    is_verified = models.BooleanField(default=False)

    objects = ElonManager()

    def __str__(self):
        return f"{self.author}"