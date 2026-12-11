# from django.shortcuts import render,redirect
# from .models import Customer
# from Inventory.models import Product
# from django.views import View
# from .forms import *
# from .models import order
# from django.contrib.auth.mixins import LoginRequiredMixin


# # def addcustomer(request):
# #   context={
# #     "customerf": Customerform
# #   }
# #   if request.method == "POST":
# #     savecustomer=Customerform(request.POST)
# #     if savecustomer.is_valid():
# #       savecustomer.save()

# #   return render(request,'customeraddform.html',context)

# # def allcustomer(request):
# #   context={
# #   "showcustomer": Customer.objects.all()
# #   }
# #   return render(request,'Allcustomer.html',context)

# # def addorder(request):
# #   context={
# #     "orderf": Orderform
# #   }
# #   if request.method == 'POST':
# #     selectpro= Product.objects.get(id=request.POST['product_reference'])
# #     amount=int(request.POST['quantity']) * selectpro.price
# #     gstamount=amount * selectpro.gst /100
# #     billamount= amount + gstamount
# #     neworder=order(customer_reference_id=request.POST['customer_reference'],
# #                    product_reference_id=request.POST['product_reference'],
# #                    order_number=request.POST['order_number'],
# #                    order_date=request.POST['order_date'],
# #                    quantity=request.POST['quantity'],
# #                    amount=amount,
                   
# #                    gstamount=gstamount,
# #                    billamount=billamount)
# #     neworder.save()
# #     return redirect('/order/allorder/')

    

  
# #   return render(request, 'Orderform.html',context)


# #  def allorders(request):
# #   context={
# #   "showorder": order.objects.all()
# #   }
# #   return render(request,'Allorder.html',context)


# # def updatecustomer(request,id):
# #   selectpro=Customer.objects.get(id=id)
# #   context={
# #       "customerf": Customerform(instance=selectpro)
# #     }
# #   if request.method == "POST":
# #    updatecus= Customerform(request.POST,instance=selectpro)
# #    updatecus.save()
# #    return redirect ('/order/allcustomer')

# #   return render(request,'customeraddform.html',context)

# # def deletecustomer(request,id):
# #   deletep=Customer.objects.get(id= id)
# #   deletep.delete()

# #   return redirect ('/order/allcustomer')


# # # def deleteorder(request,id):
# # #   deletep=order.objects.get(id= id)
# # #   deletep.delete()

# # #   return redirect ('/order/allorder/')

# # # def updateorder(request,id):
# # #   upor=order.objects.get(id=id)
# # #   context={
# # #       "orderf": Orderform(instance=upor)
# # #     }
# # #   if request.method == 'POST':
# # #       selectpro= Product.objects.get(id=request.POST['product_reference'])
# # #       amount=int(request.POST['quantity']) * selectpro.price
# # #       gstamount=amount * selectpro.gst /100
# # #       billamount= amount + gstamount

# #   #     updateorder=order.objects.filter(id=id)
# #   #     updateorder.update(customer_reference_id=request.POST['customer_reference'],
# #   #                    product_reference_id=request.POST['product_reference'],
# #   #                    order_number=request.POST['order_number'],
# #   #                    order_date=request.POST['order_date'],
# #   #                    quantity=request.POST['quantity'],
# #   #                    amount=amount,
                     
# #   #                    gstamount=gstamount,
# #   #                    billamount=billamount)
      
# #   #     return redirect('/order/allorder/')
  
      
  
    
# #   # return render(request, 'Orderform.html',context)




# # class AddCustomer(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request):
# #         context = {
# #             "customerf": CustomerForm
# #         }
# #         return render(request, 'customeraddform.html', context)

# #   def post(self, request):
# #         savecustomer = CustomerForm(request.POST,request.FILES)
# #         if savecustomer.is_valid():
# #             savecustomer.save()
# #             return redirect('/order/allcustomer/')

# #         return render(request, 'customeraddform.html', {
# #             "customerf": savecustomer
# #         })


# # class Allcustomer(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request):
# #         context = {
# #             "showcustomer": Customer.objects.all()
# #         }
# #         return render(request, 'Allcustomer.html', context)

# # class UpdateCustomer(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request,id):
# #         selectcus=Customer.objects.get(id=id)
# #         context = {
# #             "customerf": CustomerForm(instance=selectcus)
# #         }
# #         return render(request, 'Customeraddform.html', context)
# #   def post(self,request,id):
# #          selectcus=Customer.objects.get(id=id)
# #          updatecus=CustomerForm(request.POST,request.FILES ,instance=selectcus)
# #          updatecus.save()
# #          return redirect('/order/allcustomer')

# # class DeleteCustomer(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self,request,id):
# #           deletecus=Customer.objects.get(id=id)
# #           deletecus.delete()
# #           return redirect('/order/allcustomer')


# # class AddOrder(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request):
# #         context = {
# #             "orderf": OrderForm
# #         }
# #         return render(request, 'Orderform.html', context)

# #   def post(self, request):
# #         selectpro = Product.objects.get(
# #             id=request.POST['product_reference']
# #         )
# #         amount = int(request.POST['quantity']) * selectpro.price
# #         gstamount = amount * selectpro.gst / 100
# #         billamount = amount + gstamount

# #         neworder = order(
# #             customer_reference_id=request.POST['customer_reference'],
# #             product_reference_id=request.POST['product_reference'],
# #             order_number=request.POST['order_number'],
# #             order_date=request.POST['order_date'],
# #             quantity=request.POST['quantity'],
# #             amount=amount,
# #             gstamount=gstamount,
# #             billamount=billamount
# #         )
# #         neworder.save()

# #         return redirect('/order/allorder/')

# # class AllOrder(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request):
# #         context = {
# #             "showorder": order.objects.select_related('product_reference').all()
# #         }
# #         return render(request, 'Allorder.html', context)

# # class DeleteOrder(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request, id):
# #         deletep = order.objects.get(id=id)
# #         deletep.delete()
# #         return redirect('/order/allorder/')

    
# # class UpdateOrder(LoginRequiredMixin,View):
# #   login_url='/'
# #   def get(self, request, id):
# #         upor = order.objects.get(id=id)
# #         context = {
# #             "orderf": OrderForm(instance=upor)
# #         }
# #         return render(request, 'Orderform.html', context)

# #   def post(self, request, id):
# #         selectpro = Product.objects.get(
# #             id=request.POST['product_reference']
# #         )
# #         amount = int(request.POST['quantity']) * selectpro.price
# #         gstamount = amount * selectpro.gst / 100
# #         billamount = amount + gstamount

# #         updateorder = order.objects.filter(id=id)
# #         updateorder.update(
# #             customer_reference_id=request.POST['customer_reference'],
# #             product_reference_id=request.POST['product_reference'],
# #             order_number=request.POST['order_number'],
# #             order_date=request.POST['order_date'],
# #             quantity=request.POST['quantity'],
# #             amount=amount,
# #             gstamount=gstamount,
# #             billamount=billamount
# #         )

# #         return redirect('/order/allorder/')

    

    

    

    
 
# from rest_framework.views import APIView
# from rest_framework.response import Response

# from .serializers import Customerserializers,Orderserializers
# from .models import *

# class CustomerView(APIView):
#     def post(self,request):
#         newcus=Customerserializers(data=request.data)
#         if newcus.is_valid():
#             newcus.save()
#             return Response("new customer added successfully")
#         else:
#             return Response(newcus.errors)

#     def get(self,request,id=None):
#         if id==None:
#             selectcus=Customer.objects.all()
#             allcus=Customerserializers(selectcus,many=True).data
#             return Response(allcus)
#         else:
#             selectcus=Customer.objects.get(id=id)
#             allcus=Customerserializers(selectcus).data
#             return Response(allcus)
#     def patch(self,request,id):
#         selectcus=Customer.objects.get(id=id)
#         up=Customerserializers(selectcus,data=request.data ,partial=True)
#         if up.is_valid():
#                     up.save()
#                     return Response("customer updated successfully")
#         else:
#                     return Response(up.errors)
#     def delete(self,request,id):
#         selectcus=Customer.objects.get(id=id)
#         selectcus.delete()
#         return Response("customer deleted successfully")

    

# #  MODEL VIEWSET
from rest_framework.viewsets import ModelViewSet
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated


class Customerview(ModelViewSet):
    permission_classes=[IsAuthenticated]
    queryset=Customer.objects.all()
    serializer_class=Customerserializers





class OrderViewSet(ModelViewSet):
    permission_classes=[IsAuthenticated]
    queryset = order.objects.select_related(
        'customer_reference',
        'product_reference'
    ).all()

    serializer_class = OrderSerializer
    # def create(self, request, *args, **kwargs):

    #     print("ORDER VIEWSET CALLED")
    #     print("REQUEST DATA:", request.data)

    #     return super().create(request, *args, **kwargs)


    

