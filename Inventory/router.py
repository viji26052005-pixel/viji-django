from rest_framework.routers import DefaultRouter
from .views import *

Product_router=DefaultRouter()
Product_router.register(r'product',Productview)