
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import ensure_csrf_cookie
from django.http import JsonResponse
from django.utils.decorators import method_decorator

from django.views.decorators.csrf import ensure_csrf_cookie, csrf_protect
from django.middleware.csrf import get_token



from .models import *
from .serializers import *


# CSRF Token
@ensure_csrf_cookie
def csrf(request):
    return JsonResponse({
        "csrfToken": get_token(request)
    })

# User Registration
class UserView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')

        if User.objects.filter(username=username).exists():
            return Response(
                {"message": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        new_user = User(username=username)
        new_user.set_password(password)
        new_user.save()

        return Response(
            {"message": "New user created successfully"},
            status=status.HTTP_201_CREATED
        )


# User Login
@method_decorator(ensure_csrf_cookie, name='dispatch')
class userloginview(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')
        role = request.data.get('role')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_staff or user.is_superuser:
                user_role = 'admin'
            else:
                user_role = 'customer'

            if role != user_role:
                return Response(
                    {
                        "message": "You are not authorized for this role"
                    },
                    status=status.HTTP_403_FORBIDDEN
                )

            login(request, user)

            return Response(
                {
                    "message": "Login successful",
                    "username": user.username,
                    "role": user_role
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "message": "Invalid username or password"
            },
            status=status.HTTP_401_UNAUTHORIZED
        )


# User Logout
class userlogoutview(APIView):

    def post(self, request):

        logout(request)

        return Response({
            "message": "Logout successful"
        })
