from django.urls import path
from . import views

urlpatterns = [
    path('', views.room_list, name='room_list'),
    path('pdf/<int:booking_id>/', views.generate_pdf, name='generate_pdf'),
]