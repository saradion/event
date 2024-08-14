from django.urls import path, include
from django.conf import settings
from django.views import View
from rest_framework.routers import DefaultRouter
from .views import main_page


urlpatterns = [
    path('', main_page.as_view(), name='home'),
    path('api/mainpage/', main_page.as_view(), name='home'),
]