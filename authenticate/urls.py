from django.urls import path
from .views import userloginview,UserView
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
urlpatterns=[
  path('login/',userloginview.as_view()),
  path('signup/',UserView.as_view()),
  path('token/',TokenObtainPairView.as_view()),
  path('refresh/',TokenRefreshView.as_view())
  
]