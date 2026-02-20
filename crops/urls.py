from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("manual/", views.dashboard, name="manual"),        # same page (single scroll page)
    path("auto-detect/", views.dashboard, name="auto_detect"),  # same page
]
