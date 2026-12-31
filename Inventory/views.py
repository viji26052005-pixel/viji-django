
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

