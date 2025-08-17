from django.urls import path
from . import views

urlpatterns = [
    path('summarize/', views.summarize_api, name='summarize_api'),
    path('send_email/', views.send_email_api, name='send_email_api'),
    path('', views.home, name='home'),
]
