from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer, LoginSerializer, ReadUserSerializer
from .models import CustomUser
from Elonlar.models import Elon

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def register(request):

    serializer = RegisterSerializer(data = request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user = user)
        return Response({"message":token.key}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_200_OK)    

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def login(request):

    serializer = LoginSerializer(data = request.data)
    if serializer.is_valid():
        user = serializer.validated_data
        token, created = Token.objects.get_or_create(user = user)
        message  = {
            "message":token.key,
            "user_ism": user.ism,
            "user_familya": user.familya
        }
        return Response(message, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def is_create_content(request):
    user = request.user
    return Response({"message":user.is_create_content},status=status.HTTP_200_OK)

    #return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def logout(request):

    try:
        request.user.auth_token.delete()
        return Response({"detail": "Muvaffaqiyatli logout qilindi!"}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def get_statistika(request):

    yordam_oluvchilar = Elon.objects.filter(is_verified=True).all().count()
    yordam_beruvchilar = CustomUser.objects.all().count() - yordam_oluvchilar

    return Response({"yordam_oluvchilar":yordam_oluvchilar, "yordam_beruvchilar":yordam_beruvchilar}, status=status.HTTP_200_OK)
