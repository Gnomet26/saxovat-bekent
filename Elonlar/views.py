from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from .serializers import CreateElonSerializer, ReadElonSerializer
from .pagination import ElonPagination
from .models import Elon
from django.contrib.auth import get_user_model

User = get_user_model()

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def elon_create(request):
    user = request.user
    if not user.is_create_content:
        print("Updating user data ...")
        User.objects.filter(passport_id = request.user.passport_id).update(is_create_content=True)
        print("Update user compate")
        serializer = CreateElonSerializer(data = request.data, context = {'request':request})
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"E`lon muvofaqiyatli yaratildi"})
        return Response(serializer.errors, status=status.HTTP_201_CREATED)
    return Response({"message":"Eloningiz yaratilgan, Admin tasdiqlashini kuting"})
    #return Response({"message":"Elon yarstildi"}, status=status.HTTP_201_CREATED)

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def elon_get_me(request):
    mening_elonim = Elon.objects.filter(author = request.user, is_verified = True).first()
    if mening_elonim:
        serializer = ReadElonSerializer(instance=mening_elonim)
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response({"message":"Xatolik, qayta urinib ko'ring"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def is_verified_me(request):
    mening_elonim = Elon.objects.filter(author = request.user).first()
    if mening_elonim:
        return Response({"message":mening_elonim.is_verified}, status = status.HTTP_200_OK)
    return Response({"message":"elon not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def elon_get_all(request):

    contents = Elon.objects.filter(is_verified = True).order_by('-created_at')
    paginator = ElonPagination()
    result_page = paginator.paginate_queryset(contents, request)
    serializer = ReadElonSerializer(result_page, many=True)
    return paginator.get_paginated_response(serializer.data)
