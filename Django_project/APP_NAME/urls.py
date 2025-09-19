from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path ("learn", views.learn, name="learn"),
    path("cs50", views.cs50, name = "cs50"),
    path("<str:name>", views.greet, name="greet")
]