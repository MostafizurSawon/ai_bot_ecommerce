from django.urls import path
from .views import chat, home

urlpatterns = [
    path("", home, name="home"),
    path("<slug:slug>/", chat, name="chat"),  
]