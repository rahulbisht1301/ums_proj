from django.urls import path
from . import views

urlpatterns = [
    path('', views.email_dashboard, name='email_dashboard'),
    path('send/', views.send_single_email, name='send_single_email'),
    path('send-bulk/', views.send_bulk_email, name='send_bulk_email'),
]
