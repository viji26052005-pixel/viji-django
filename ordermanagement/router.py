# from rest_framework.routers import DefaultRouter
# from .views import *

# Customer_router=DefaultRouter()
# Customer_router.register(r'customer',Customerview)

from rest_framework.routers import DefaultRouter
from .views import *

Customer_router = DefaultRouter()
Customer_router.register(
    'customer',
    Customerview,
    basename='customer'
)

Order_router = DefaultRouter()
Order_router.register(
    'order',
    OrderViewSet,
    basename='order'
)