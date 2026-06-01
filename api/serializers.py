from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Product, Batch, BatchParameter, Alert

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['user', 'created_at']

class BatchParameterSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchParameter
        fields = '__all__'

class BatchSerializer(serializers.ModelSerializer):
    parameters = BatchParameterSerializer(read_only=True, required=False)
    product_name = serializers.SerializerMethodField()

    class Meta:
        model = Batch
        fields = '__all__'
        read_only_fields = ['created_at']

    def get_product_name(self, obj):
        try:
            return obj.product.name if obj.product else ''
        except:
            return ''

class AlertSerializer(serializers.ModelSerializer):
    batch_id_str = serializers.SerializerMethodField()

    class Meta:
        model = Alert
        fields = '__all__'
        read_only_fields = ['created_at']

    def get_batch_id_str(self, obj):
        try:
            return obj.batch.batch_id if obj.batch else ''
        except:
            return ''