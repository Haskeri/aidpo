from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ComputerSaleViewSet

router = DefaultRouter()
router.register(r'pc-sales', ComputerSaleViewSet, basename='pc-sale')

urlpatterns = [
    path('', include(router.urls)),
]
