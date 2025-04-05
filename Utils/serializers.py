from rest_framework import serializers
from .models import UtilData

class ReadUtilDataSerializer(serializers.ModelSerializer):

    class Meta:
        model = UtilData
        fields = ['ism', 'familya', 'karta_raqam', 'tel_raqam']