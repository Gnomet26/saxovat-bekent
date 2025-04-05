from rest_framework import serializers
from .models import CustomUser

class RegisterSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = CustomUser
        fields = ('ism', 'familya', 'tel_raqam', 'passport_id', 'password')

    def create(self, validated_data):
        
        if not validated_data.get('ism'):
            raise serializers.ValidationError("Ism kiritilishi kerak")
        if not validated_data.get('familya'):
            raise serializers.ValidationError("Familya kiritilishi kerak")
        if not validated_data.get('tel_raqam'):
            raise serializers.ValidationError("Telefon raqam kiritilishi kerak")
        if not validated_data.get('passport_id'):
            raise serializers.ValidationError("Passport ma`lumotlari kiritilishi kerak")
        if not validated_data.get('password'):
            raise serializers.ValidationError("Parol kiritilishi kerak")
        
        validated_data.setdefault("is_staff", False)
        validated_data.setdefault("is_superuser", False)
        validated_data.setdefault("is_create_content", False)
        validated_data.setdefault("is_active", True)
        return CustomUser.objects.create(**validated_data)

class LoginSerializer(serializers.Serializer):
    passport_id = serializers.CharField(max_length=20)
    password = serializers.CharField(max_length = 20)

    def validate(self, attrs):
        passport_id = attrs.get('passport_id')
        password = attrs.get('password')

        if passport_id:
            user = CustomUser.objects.filter(passport_id = passport_id).first()
            if user:
                if user.check_password(password):
                    return user
                raise serializers.ValidationError("Parol xato, qaytadan urinib ko'ring")
            raise serializers.ValidationError("Bunday foydalanuvchi mavjud emas")
        raise serializers.ValidationError("Login uchun Passport ma'lumotlarini kiriting")
    
class ReadUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser
        fields = ['ism', 'familya', 'passport_id', 'tel_raqam']