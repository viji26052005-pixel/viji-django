# from django.urls import path
# from .views import *
# urlpatterns=[
#   # path('',homepage),
#   # path('about/',aboutpage ),
#   path('addproduct/',addproductview.as_view()),
#   path('allproduct/',allproductview.as_view()),
#   path('deleteproduct/<int:id>',deleteview.as_view(),name='deleteproduct'),
#   path('updateproduct/<int:id>',updateproduct.as_view(),name='updateproduct')
# ]
# API VIEW URLS
# from django.urls import path
# from .views import *
# urlpatterns=[
# #   
#    path('productdetails',ProductView.as_view()),
   
#    path('productdetails/<int:id>',ProductView.as_view())
# #   path('updateproduct/<int:id>',updateproduct.as_view(),name='updateproduct')
# ]

# MODEL VIEWSET

from django.urls import path, include
from .router import Product_router
from .views import Productview, chatbot

urlpatterns = [
    path('api/', include(Product_router.urls)),
    path('chatbot/', chatbot, name='chatbot'),
]

# generics urls

# from django.urls import path
# from .views import *

# urlpatterns=[
#     path('productlistcreate',Productview.as_view()),
#     path('productupdatedel/<int:pk>',Productviewid.as_view())
      
# ]

