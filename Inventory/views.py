# from django.shortcuts import render,redirect
# from .forms import *
# from django.views import View
# from django.contrib.auth.mixins import LoginRequiredMixin

# # def homepage(request):
# #   data={
# #     "name":"viji",
# #     "age":22,
# #     "marks":[90,78,56],
# #     "user":{
# #       "id":1,
# #       "name":"jai"
# #     }
# #   }
# #   return render(request,'index.html',data)
# # def aboutpage(request):
 
# #   return render(request,'about.html')

# # def addproduct(request):
# #   context={
# #     "productf": Productform
# #   }
# #   if request.method == "POST":
# #     saveproduct=Productform(request.POST)
# #     if saveproduct.is_valid():
# #       saveproduct.save()

# #   return render(request,'AddProduct.html',context)

# # def allproduct(request):
# #   context={
# #   "showproduct": Product.objects.all()
# #   }
# #   return render(request,'Allproducts.html',context)

# # def deleteproduct(request,id):
# #   deletep=Product.objects.get(id= id)
# #   deletep.delete()
# #   return redirect ('/Inventory/allproduct/')

# # def updateproduct(request,id):
# #   selectpro=Product.objects.get(id=id)
# #   context={
# #       "productf": Productform(instance=selectpro)
# #     }
# #   if request.method == "POST":
# #    updatepro= Productform(request.POST,instance=selectpro)
# #    updatepro.save()
# #    return redirect ('/Inventory/allproduct/')

# #   return render(request,'AddProduct.html',context)

#  class addproductview(View):
#   def get(self,request):
#     context={
#         "productf": Productform
#       }
#     return render(request,'AddProduct.html',context)
#   def post(self,request):
#      saveproduct=Productform(request.POST,request.FILES)
#      if saveproduct.is_valid():
#           saveproduct.save()
#           return redirect ('/Inventory/allproduct/')
     
# class allproductview(LoginRequiredMixin,View):
#   login_url='/'
#   def get(self,request):

#     context={
#        "showproduct": Product.objects.all()
#              }
#     return render(request,'Allproducts.html',context)
# class deleteview(LoginRequiredMixin,View):
#    login_url='/'
#    def get(self,request,id):
#     deletep=Product.objects.get(id= id)
#     deletep.delete()
#     return redirect ('/Inventory/allproduct/')


# class updateproduct(LoginRequiredMixin,View):
#   login_url='/'
#   def get(self,request,id):
     
#     selectpro=Product.objects.get(id=id)
#     context={
#           "productf": Productform(instance=selectpro)
#         }
#     return render(request,'AddProduct.html',context)
  
#   def post(self,request,id):
#     selectpro=Product.objects.get(id=id)
#     updatepro= Productform(request.POST,instance=selectpro)
#     updatepro.save()
#     return redirect ('/Inventory/allproduct/')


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

# from .serializers import Productserializers
# from .models import *
# class CustomerView(APIView):
#      def post(self,request):
#          newpro=ProductSerializers(data=request.data)
#          if newpro.is_valid():
#              newpro.save()
#              return Response("newproduct added successfully")
#          else:
#              return Response(newpro.errors)

#      def get(self,request,id=None):
#          if id==None:
#              selectpro=Product.objects.all()
#              allpro=ProductSerializers(selectpro,many=True).data
#              return Response(allpro)
#          else:
#              selectpro=Product.objects.get(id=id)
#              allpro=ProductSerializers(selectpro).data
#              return Response(allpro)
#      def patch(self,request,id):
#          selectpro=Product.objects.get(id=id)
#          up=ProductSerializers(selectpro,data=request.data ,partial=True)
#          if up.is_valid():
#                      up.save()
#                      return Response("product updated successfully")
#          else:
#                      return Response(up.errors)
#      def delete(self,request,id):
#          selectpro=Product.objects.get(id=id)
#          selectpro.delete()
#          return Response("product deleted successfully")

from rest_framework import status























#  MODEL VIEWSET

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser

from .models import Product
from .serializers import Productserializers

from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie, csrf_exempt
from django.middleware.csrf import get_token
from django.views.decorators.http import require_POST

import os
import json
import requests


# =====================================
# PRODUCT API - IMAGE UPLOAD
# =====================================

class Productview(ModelViewSet):

    queryset = Product.objects.all().order_by('-id')

    serializer_class = Productserializers

    permission_classes = [IsAuthenticated]

    authentication_classes = [SessionAuthentication]

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser
    ]


# =====================================
# CSRF TOKEN
# =====================================

@ensure_csrf_cookie
def csrf_token_view(request):

    return JsonResponse({
        'message': 'CSRF token set successfully',
        'csrfToken': get_token(request)
    })


# =====================================
# GEMINI AI CHATBOT
# =====================================

@csrf_exempt
@require_POST
def chatbot(request):

    try:

        data = json.loads(request.body)

        question = data.get("question", "").strip()

        if not question:

            return JsonResponse({
                "error": "Please enter a question"
            }, status=400)

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:

            return JsonResponse({
                "error": "Gemini API key is missing"
            }, status=500)

        url = (
            "https://generativelanguage.googleapis.com/"
            "v1beta/models/gemini-3.5-flash-lite:generateContent"
        )

        response = requests.post(

            url,

            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key
            },

            json={
                "contents": [
                    {
                        "parts": [
                            {
                                "text": question
                            }
                        ]
                    }
                ]
            },

            timeout=60
        )

        if response.status_code != 200:

            return JsonResponse({

                "error": "Gemini API error",

                "status_code": response.status_code,

                "details": response.text[:2000]

            }, status=502)

        result = response.json()

        answer = (
            result["candidates"][0]
            ["content"]["parts"][0]["text"]
        )

        return JsonResponse({
            "answer": answer
        })

    except requests.exceptions.Timeout:

        return JsonResponse({
            "error": "Gemini API request timed out"
        }, status=504)

    except requests.exceptions.ConnectionError as e:

        print("Connection error:", str(e))

        return JsonResponse({
            "error": "Internet, DNS, SSL or proxy connection problem"
        }, status=502)

    except requests.exceptions.RequestException as e:

        print("Request error:", str(e))

        return JsonResponse({
            "error": "Gemini request failed",
            "details": str(e)[:500]
        }, status=502)

    except (KeyError, IndexError, TypeError):

        return JsonResponse({
            "error": "Invalid Gemini response"
        }, status=502)

    except json.JSONDecodeError:

        return JsonResponse({
            "error": "Invalid JSON request"
        }, status=400)

    except Exception as e:

        print("Chatbot error:", str(e))

        return JsonResponse({
            "error": "Unexpected error",
            "details": str(e)[:500]
        }, status=500)



# GENERIC

# from rest_framework import generics
# from .models import *
# from .serializers import *

# class Productview(generics.ListCreateAPIView):
#     def get_queryset(self):
#         return Product.objects.filter(productname='pencil') 
    
#     def perform_create(self, serializer):
#         return serializer.save(image='muruga_pRrTRJ9.jpg')

    
#     queryset=Product.objects.all()
#     serializer_class=ProductSerializers



# class Productviewid(generics.RetrieveUpdateDestroyAPIView):

#     def perform_update(self, serializer):
#         return serializer.save(image='product.webp')
#     queryset=Product.objects.all()
#     serializer_class=ProductSerializers

