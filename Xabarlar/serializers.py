from rest_framework import serializers
from .models import Xabar

class CreateXabarSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Xabar
        fields = ['xabar_matn']

    def create(self, validated_data):
        request = self.context.get('request')
        if request and hasattr(request ,'user'):
            validated_data['author'] = request.user 
            validated_data['ism'] = request.user.ism
            validated_data['familya'] = request.user.familya
            return Xabar.objects.create(**validated_data)


class ReadXabarSerializer(serializers.ModelSerializer):

    class Meta:
        model = Xabar
        fields = ['xabar_matn', 'javob_matn', 'is_read', 'created_at']