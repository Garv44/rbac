from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
import json
import warnings
warnings.filterwarnings("ignore")
from django.contrib.auth.decorators import login_required
from dotenv import load_dotenv
load_dotenv()
import requests


# Create your views here.
# def index(request):
#     return render(request, 'index.html')


from rest_framework.views import APIView
from rest_framework.response import Response
from useraccess.permissions import RBACPermission
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Product


class CreateProductAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]
    required_permission = "product.create"

    def post(self, request):
        org_id = request.headers.get("X-ORG-ID")
        name = request.data.get("name")

        product = Product.objects.create(
            name=name,
            organization_id=org_id
        )

        return Response({
            "id": product.id,
            "name": product.name,
            "message": "Product created"
        })


class ViewProductAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]
    required_permission = "product.view"

    def get(self, request):
        org_id = request.headers.get("X-ORG-ID")

        products = Product.objects.filter(organization_id=org_id)

        return Response({
            "products": [
                {"id": p.id, "name": p.name}
                for p in products
            ]
        })


class UpdateProductAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]
    required_permission = "product.update"

    def put(self, request, pk):
        name = request.data.get("name")

        product = Product.objects.get(pk=pk)
        product.name = name
        product.save()

        return Response({"message": "Product updated"})


class DeleteProductAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]
    required_permission = "product.delete"

    def delete(self, request, pk):
        Product.objects.filter(pk=pk).delete()
        return Response({"message": "Product deleted"})


from django.views.decorators.csrf import csrf_exempt
import json

from rest_framework_simplejwt.views import TokenObtainPairView

class LoginAPI(TokenObtainPairView):
    pass



def login_page(request):
    return render(request, "index.html")


@csrf_exempt
def login_form_api(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=400)

    data = json.loads(request.body)

    username = data.get("username")
    password = data.get("password")
    org_id = data.get("org_id")
    action = data.get("action")   # create | view | update | delete

    # JWT login
    login_response = requests.post(
        "http://127.0.0.1:8000/api/login/",
        json={
            "username": username,
            "password": password
        }
    )

    if login_response.status_code != 200:
        return JsonResponse({
            "error": "Invalid credentials",
            "jwt_status": login_response.status_code,
            "jwt_response": login_response.text
        }, status=401)

    token = login_response.json()["access"]

    headers = {
        "Authorization": f"Bearer {token}",
        "X-ORG-ID": org_id
    }

    # Route API based on button clicked
    if action == "create":
        api_response = requests.post(
            "http://127.0.0.1:8000/products/create/",
            headers=headers,
            json={"name": "Test Product"}
        )

    elif action == "view":
        api_response = requests.get(
            "http://127.0.0.1:8000/products/",
            headers=headers
        )

    elif action == "update":
        api_response = requests.put(
            "http://127.0.0.1:8000/products/1/update/",
            headers=headers,
            json={"name": "Updated Product"}
        )

    elif action == "delete":
        api_response = requests.delete(
            "http://127.0.0.1:8000/products/1/delete/",
            headers=headers
        )

    else:
        return JsonResponse({"error": "Invalid action"}, status=400)

    try:
        api_data = api_response.json()
    except:
        api_data = api_response.text

    return JsonResponse({
        "login": "success",
        "action": action,
        "api_status": api_response.status_code,
        "api_response": api_data
    })