
# from django.urls import path
# from .views import *


#  urlpatterns = [
#      path('addcustomer/', AddCustomer.as_view()),
#      path('allcustomer/', Allcustomer.as_view()),
    
#      path('addorder/', AddOrder.as_view()),
#      path('allorder/', AllOrder.as_view()),
    
#      path('deletecustomer/<int:id>', DeleteCustomer.as_view(), name='deletecustomer'),
#      path('updatecustomer/<int:id>', UpdateCustomer.as_view(), name='updatecustomer'),
#      path('deleteorder/<int:id>', DeleteOrder.as_view(), name='deleteorder'),
#      path('updateorder/<int:id>', UpdateOrder.as_view(), name='updateorder'),
   
# ]

# from django.urls import path
# from .views import *
# urlpatterns=[
  
#    path('customerdetails/',CustomerView.as_view()),
   
#    path('customerdetails/<int:id>',CustomerView.as_view()),

   
   
  

   
   
#    path('updateproduct/<int:id>',updateproduct.as_view(),name='updateproduct')
# ]



from django.urls import path,include
from .router import *


urlpatterns=[
    path('api/',include (Customer_router.urls)),
     path('api/', include(Order_router.urls)),
   

   
]

