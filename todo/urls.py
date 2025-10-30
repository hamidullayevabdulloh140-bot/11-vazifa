from django.urls import path
from . import views

urlpatterns = [
    path('', views.ads_list, name='ads_list'),
    path('update/<int:pk>/', views.ads_update, name='ads_update'),
    path('delete/<int:pk>/', views.ads_delete, name='ads_delete'),
]
