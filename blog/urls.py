from django.urls import path
from . views import post_detail,home

urlpatterns = [
    path('', home, name='home'),
    path('<str:slug>/', post_detail, name='post_detail'),
]