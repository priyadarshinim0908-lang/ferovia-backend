from rest_framework import serializers
from .models import Product, Batch, BatchParameter, BatchYield, Alert


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class BatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Batch
        fields = '__all__'


class BatchParameterSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchParameter
        fields = '__all__'


class BatchYieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchYield
        fields = '__all__'


class AlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alert
        fields = '__all__'