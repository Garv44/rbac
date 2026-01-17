from django.urls import path, include
from . import views
from .views import LoginAPI
from .views import CreateProductAPI, ViewProductAPI, UpdateProductAPI, DeleteProductAPI

app_name = 'useraccess'

urlpatterns = [
    # path('', views.index, name='index'),
    path('login/', views.login_page, name='login'),
    path('login_form_api/', views.login_form_api, name='login_form_api'),
    path("api/login/", LoginAPI.as_view(), name="api_login"),
    path("products/", ViewProductAPI.as_view()),
    path("products/create/", CreateProductAPI.as_view()),
    path("products/<int:pk>/update/", UpdateProductAPI.as_view()),
    path("products/<int:pk>/delete/", DeleteProductAPI.as_view()),
]