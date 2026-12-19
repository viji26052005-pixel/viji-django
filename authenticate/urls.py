# from django.urls import path

# from .views import (
#     csrf,
#     UserView,
#     userloginview,
#     userlogoutview
# )

# urlpatterns = [

#     path(
#         'csrf/',
#         csrf,
#         name='csrf'
#     ),

#     path(
#         'register/',
#         UserView.as_view(),
#         name='register'
#     ),

#     path(
#         'login/',
#         userloginview.as_view(),
#         name='login'
#     ),

#     path(
#         'logout/',
#         userlogoutview.as_view(),
#         name='logout'
#     ),

# ]

from django.urls import path

from .views import (
    UserView,
    userloginview,
    userlogoutview
)

urlpatterns = [

    path(
        'register/',
        UserView.as_view(),
        name='register'
    ),

    path(
        'login/',
        userloginview.as_view(),
        name='login'
    ),

    path(
        'logout/',
        userlogoutview.as_view(),
        name='logout'
    ),

]
