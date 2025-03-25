from django.db import models

class UtilData(models.Model):

    karta_raqam = models.CharField(max_length=20)
    ism = models.CharField(max_length=20)
    familya = models.CharField(max_length=20)
    tel_raqam = models.CharField(max_length=20)