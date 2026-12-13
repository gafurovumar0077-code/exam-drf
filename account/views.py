from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from rest_framework import status
from django.contrib.auth.decorators import login_required

# Create your viewsfrom here.

@api_view(['POST'])
def registrate(request):
    username = request.data.get("username")
    password = request.data.get("password")
    password2 = request.data.get("password2")
    if not username or not password or not password2:
        return Response({"message":"all enter wrong"}, status=status.HTTP_400_BAD_REQUEST)
    if password != password2:
        return Response({"message":"the passwords are not muches"}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.filter(username=username).exists()
    if user:
        return Response({"message":"the user like this is also there"}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, password=password)
    return Response({"message":"account created successfully"}, status=status.HTTP_200_OK)



@api_view(["POST"])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    if not username or not password:
        return Response({"message":"all enters are wrong"}, status=status.HTTP_400_BAD_REQUEST)
    user = authenticate(request=request, username=username, password=password)
    if not user:
        return Response({"message":"user not found"}, status=status.HTTP_400_BAD_REQUEST)
    login(request, user)
    return Response({"message":"login successfully"}, status=status.HTTP_200_OK)



@api_view(["GET"])
@login_required
def logout_user(request):
    if logout_user(request):
        logout(request)
        return Response({"message":"logout successfully"}, status=status.HTTP_200_OK)
    return Response({'message':"user not found for logout"}, status=status.HTTP_404_NOT_FOUND)



@api_view(['POST'])
@login_required
def change_password(request):
    old_password = request.data.get('old_password')
    new_password = request.data.get('new_password')
    if not old_password or not new_password:
        return Response({'message': 'all enters are wrong'},status=status.HTTP_400_BAD_REQUEST)
    if not request.user.check_password(old_password):
        return Response({'message': 'old password is wrong'},status=status.HTTP_400_BAD_REQUEST)
    request.user.set_password(new_password)
    request.user.save()
    return Response({'message': 'Password changed successfully. Login again.'},status=status.HTTP_200_OK)