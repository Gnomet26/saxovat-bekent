from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from .serializers import ReadSerializer
from .models import Xizmat

@api_view(['GET'])
@permission_classes([AllowAny])
@authentication_classes([])
def get_data(request):

    data = Xizmat.objects.all()
    serializer = ReadSerializer(instance=data, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)