from rest_framework import serializers
from .models import Elon

class CreateElonSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Elon
        fields = ['elon_matni', 'rasm_1', 'rasm_2', 'rasm_3', 'rasm_4', 'shaxar', 'tuman','passport_old_rasm', 'passport_orqa_rasm', 'guvohnoma_rasm','karta_raqam']

    def create(self, validated_data):
        request = self.context.get('request')  
        if request and hasattr(request, "user"): 
            validated_data['author'] = request.user 
            validated_data['ism'] = request.user.ism
            validated_data['familya'] = request.user.familya
            validated_data['tel_raqam'] = request.user.tel_raqam
            validated_data['passport_id'] = request.user.passport_id
            return Elon.objects.create(**validated_data)

class ReadElonSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Elon
        fields = ['ism', 'familya', 'tel_raqam', 'elon_matni', 'shaxar', 'tuman','karta_raqam', 'rasm_1', 'rasm_2', 'rasm_3', 'rasm_4']
