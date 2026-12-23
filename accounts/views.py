from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, LoginSerializer


@api_view(['POST'])
def register_view(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'вы успешно зарегистрированы'})
    return Response(serializer.errors)


@api_view(['POST'])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors)
    user = authenticate(
        username=serializer.validated_data['username'],
        password=serializer.validated_data['password'],
    )
    if user is None:
        return Response({'error': 'неверный логин или пароль'})
    refresh = RefreshToken.for_user(user)
    return Response({
        'message': 'вы успешно вошли',
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    })


@api_view(['POST'])
def logout_view(request):
    refresh = request.data.get('refresh')
    if not refresh:
        return Response({'error': 'передайте refresh токен'})
    try:
        RefreshToken(refresh).blacklist()
    except TokenError:
        return Response({'error': 'токен неверный или уже недействителен'})
    return Response({'message': 'вы успешно вышли с аккаунта'})
