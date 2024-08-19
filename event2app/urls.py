from django.urls import path
from . import views


urlpatterns = [
    path('', views.main_page.as_view(), name='home'),
    path('signup/', views.signupAPIView.as_view(), name='signup'),
]