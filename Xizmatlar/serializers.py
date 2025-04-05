from rest_framework import serializers
from .models import Xizmat

class ReadSerializer(serializers.ModelSerializer):

	class Meta:
		model = Xizmat
		fields = ["xizmat_nomi", "path_urll", "icon"]
