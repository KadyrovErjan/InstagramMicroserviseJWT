from django.urls import path
from .views import *


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('profile_list/', UserProfileListAPIView.as_view(), name='profile_list'),
    path('profile_create/', UserProfileCreateAPIView.as_view(), name='profile_create'),

]