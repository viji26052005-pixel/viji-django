
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate, login, logout
from rest_framework import status
from django.contrib.auth.models import User

from .models import *
from .serializers import *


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

            # Check Admin or Customer Role
            if user.is_staff or user.is_superuser:
                user_role = 'admin'
            else:
                user_role = 'customer'

            # Validate selected role
            if role != user_role:
                return Response(
                    {
                        "message": "You are not authorized for this role"
                    },
                    status=status.HTTP_403_FORBIDDEN
                )

            # Login user
            login(request, user)

            return Response({

                "message": "Login successful",
                "username": user.username,
                "role": user_role

            }, status=status.HTTP_200_OK)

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
