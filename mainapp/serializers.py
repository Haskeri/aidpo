from rest_framework import serializers

from .models import ComputerSale


class ComputerSaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComputerSale
        fields = '__all__'
