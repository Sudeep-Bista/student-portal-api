# from django.shortcuts import render
# from rest_framework.views import APIView
# from django.contrib.auth.models import User
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from rest_framework import status




# class RegisterView(APIView):
#     def post(self,request):
#         username = request.data.get("username")
#         password = request.data.get("password")

#         if User.objects.filter(username=username).exists():
#             return Response({"error": "User already exists"}, status= 400)
            
#         user = User.objects.create_user(
#             username = username,
#             password=password
#         )
#         return Response({"message": "User registered successfully"})
    
# class ProfileView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get (self, request):
#         return Response({
#             "username": request.user.username,
#             "id": request.user.id
#         })

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Register page
def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'accounts/register.html')


# Login page
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('profile')

    return render(request, 'accounts/login.html')


# Profile page (protected)
@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')

