
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from rest_framework.authentication import SessionAuthentication
# from rest_framework import status

# from django.contrib.auth import authenticate, login, logout, get_user_model

# from django.views.decorators.csrf import (
#     ensure_csrf_cookie,
#     csrf_protect
# )

# from django.http import JsonResponse
# from django.utils.decorators import method_decorator
# from django.middleware.csrf import get_token


# User = get_user_model()


# # CSRF Token API
# @ensure_csrf_cookie
# def csrf(request):
#     return JsonResponse({
#         "csrfToken": get_token(request)
#     })


# # User Registration
# @method_decorator(csrf_protect, name='dispatch')
# class UserView(APIView):

#     authentication_classes = []
#     permission_classes = [AllowAny]

#     def post(self, request):

#         username = request.data.get('username')
#         password = request.data.get('password')

#         if not username or not password:
#             return Response(
#                 {"message": "Username and password are required"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         if User.objects.filter(username=username).exists():
#             return Response(
#                 {"message": "Username already exists"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         User.objects.create_user(
#             username=username,
#             password=password
#         )

#         return Response(
#             {"message": "New user created successfully"},
#             status=status.HTTP_201_CREATED
#         )


# # User Login
# @method_decorator(csrf_protect, name='dispatch')
# class userloginview(APIView):

#     authentication_classes = []
#     permission_classes = [AllowAny]

#     def post(self, request):

#         username = request.data.get('username')
#         password = request.data.get('password')
#         role = request.data.get('role')

#         if not username or not password or not role:
#             return Response(
#                 {"message": "All fields are required"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         user = authenticate(
#             request,
#             username=username,
#             password=password
#         )

#         if user is not None:

#             if user.is_staff or user.is_superuser:
#                 user_role = 'admin'
#             else:
#                 user_role = 'customer'

#             if role != user_role:
#                 return Response(
#                     {"message": "You are not authorized for this role"},
#                     status=status.HTTP_403_FORBIDDEN
#                 )

#             login(request, user)

#             return Response(
#                 {
#                     "message": "Login successful",
#                     "username": user.username,
#                     "role": user_role
#                 },
#                 status=status.HTTP_200_OK
#             )

#         return Response(
#             {"message": "Invalid username or password"},
#             status=status.HTTP_401_UNAUTHORIZED
#         )


# # User Logout
# class userlogoutview(APIView):

#     authentication_classes = [SessionAuthentication]
#     permission_classes = [IsAuthenticated]

#     def post(self, request):

#         logout(request)

#         return Response(
#             {"message": "Logout successful"},
#             status=status.HTTP_200_OK
#         )


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from rest_framework import status

from django.contrib.auth import authenticate, login, logout, get_user_model

User = get_user_model()


# User Registration
class UserView(APIView):

    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response(
                {"message": "Username and password are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(username=username).exists():
            return Response(
                {"message": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        User.objects.create_user(
            username=username,
            password=password
        )

        return Response(
            {"message": "New user created successfully"},
            status=status.HTTP_201_CREATED
        )


# User Login
class userloginview(APIView):

    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')
        role = request.data.get('role')

        if not username or not password or not role:
            return Response(
                {"message": "All fields are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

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
                    {"message": "You are not authorized for this role"},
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
            {"message": "Invalid username or password"},
            status=status.HTTP_401_UNAUTHORIZED
        )


# User Logout
class userlogoutview(APIView):

    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):

        logout(request)

        return Response(
            {"message": "Logout successful"},
            status=status.HTTP_200_OK
        )
