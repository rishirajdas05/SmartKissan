from django.urls import path
from . import views

urlpatterns = [
    path("auto-detect/", views.auto_detect_api, name="auto_detect_api"),
    path("manual/", views.manual_api, name="manual_api"),
]
