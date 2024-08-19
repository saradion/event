from django.urls import path
from . import views
from .views import 


urlpatterns = [
    path('', views.main_page.as_view(), name='home'),
    path('signup/', views.signupAPIView.as_view(), name='signup'),
    path('video/<int:video_number>/', views.video_detail, name='video_detail'),
]