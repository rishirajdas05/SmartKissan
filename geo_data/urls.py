from django.urls import path
from .api_client import get_combined_data

urlpatterns = [
    path("api/", get_combined_data, name="geo_api"),
]
