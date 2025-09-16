from django.urls import path
from . import views

urlpatterns = [
    path("", views.user_list, name="user_list"),  
    path("add/", views.user_add, name="user_add"), 
]
