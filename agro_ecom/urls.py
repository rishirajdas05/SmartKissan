from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # ✅ include crops routes -> /, /manual/, /auto-detect/
    path("", include("crops.urls")),

    # ✅ api endpoints -> /api/auto-detect/ , /api/manual/
    path("api/", include("api.urls")),
]
