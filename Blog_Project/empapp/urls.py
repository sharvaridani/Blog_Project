from django.urls import path
from . import views

urlpatterns = [
    path('empname/<str:lookup>/', views.search_name),
    path('empage/<str:lookup>/', views.search_age),
]