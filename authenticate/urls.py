
from django.urls import path
from .views import userloginview, UserView, csrf

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [
    path('csrf/', csrf, name='csrf'),

    path('login/', userloginview.as_view(), name='login'),

    path('signup/', UserView.as_view(), name='signup'),

    path('token/', TokenObtainPairView.as_view(), name='token'),

    path('refresh/', TokenRefreshView.as_view(), name='refresh'),
]
