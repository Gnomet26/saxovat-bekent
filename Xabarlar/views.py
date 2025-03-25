from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework import status
from rest_framework.response import Response
from .serializers import CreateXabarSerializer, ReadXabarSerializer
from .models import Xabar
from .pagination import XabarPaginator
from Users.models import CustomUser

@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def creat_message(request):
    
    serializer = CreateXabarSerializer(data = request.data, context={'request':request})
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"Xabar yuborildi"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def read_all_messages(request):

    user = CustomUser.objects.filter(passport_id = request.user.passport_id).first()
    my_messgae = Xabar.objects.filter(author = user).all().order_by('created_at')
    paginator = XabarPaginator()
    result_page = paginator.paginate_queryset(my_messgae, request)
    serializer = ReadXabarSerializer(result_page, many=True)
    return paginator.get_paginated_response(serializer.data)