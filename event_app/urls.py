from django.urls import path
from . import views


urlpatterns = [
    path('', views.rehome, name='rehome'),
    path('api/', views.main_page.as_view(), name='main-api'),
]



