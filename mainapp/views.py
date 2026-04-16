from rest_framework import viewsets

from .models import ComputerSale
from .serializers import ComputerSaleSerializer


class ComputerSaleViewSet(viewsets.ModelViewSet):
    queryset = ComputerSale.objects.all()
    serializer_class = ComputerSaleSerializer
