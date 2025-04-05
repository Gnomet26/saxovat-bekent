from django.db import models

class Xizmat(models.Model):

	xizmat_nomi = models.CharField(max_length=70)
	path_urll = models.TextField()
	icon = models.ImageField(upload_to="icons/")

	def __str__(self):
		return self.xizmat_nomi