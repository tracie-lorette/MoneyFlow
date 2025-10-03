from django.urls import path
from . import views

app_name = "dds"
urlpatterns = [
    path("", views.index, name="index"),
    path("add/", views.record_add, name="record_add"),
    path("directories/", views.directories, name="directories"),
]
