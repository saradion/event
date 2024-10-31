from django.urls import path
from . import views


urlpatterns = [
    #path('', views.redirect_home, name='red-home'),
    path('api/', views.main_page.as_view(), name='main-api'),
]