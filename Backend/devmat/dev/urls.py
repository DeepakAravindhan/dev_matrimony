from django.urls import path
from .views import login_api
from . import views

urlpatterns = [
    path("api/login/", login_api, name="login_api"),
    path("api/register/", views.api_register, name="api_register"),
]
