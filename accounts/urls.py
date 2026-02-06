# from django.urls import path
# from .views import RegisterView, ProfileView
# from rest_framework_simplejwt.views import TokenObtainPairView

# urlpatterns = [
#     path('register/', RegisterView.as_view()),
#     path('login/', TokenObtainPairView.as_view()),
#     path('profile/', ProfileView.as_view()),
# ]

from django.urls import path
from .views import register_view, login_view, profile_view

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('profile/', profile_view, name='profile'),
]
