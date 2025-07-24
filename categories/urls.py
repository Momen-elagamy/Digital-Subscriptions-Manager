from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet
from django.urls import path, include

router = DefaultRouter()
router.register(r'', CategoryViewSet)  # ← خليه فاضي لو عايز اللينك يبقى /categories/

urlpatterns = [
    path('', include(router.urls)),
]
