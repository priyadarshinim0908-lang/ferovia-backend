from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Product, Batch, BatchParameter, Alert
from .serializers import (
    ProductSerializer, BatchSerializer,
    BatchParameterSerializer, AlertSerializer, UserSerializer
)

class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class BatchViewSet(viewsets.ModelViewSet):
    serializer_class = BatchSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Batch.objects.filter(
            product__user=self.request.user
        ).order_by('-created_at')

class BatchParameterViewSet(viewsets.ModelViewSet):
    serializer_class = BatchParameterSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return BatchParameter.objects.filter(
            batch__product__user=self.request.user
        )

class AlertViewSet(viewsets.ModelViewSet):
    serializer_class = AlertSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Alert.objects.filter(
            batch__isnull=False,
            batch__product__user=self.request.user
        ).order_by('-created_at')

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def dashboard_stats(request):
    try:
        batches = Batch.objects.filter(product__user=request.user)
        products = Product.objects.filter(user=request.user)
        completed = batches.filter(status='Completed')
        failed = batches.filter(status='Failed').count()
        running = batches.filter(status='Running').count()
        yields = [b.yield_value for b in completed if b.yield_value]
        avg_yield = round(sum(yields) / len(yields), 1) if yields else 0
        best = completed.order_by('-yield_value').first()

        return Response({
            'total_products': products.count(),
            'total_batches': batches.count(),
            'running_batches': running,
            'completed_batches': completed.count(),
            'failed_batches': failed,
            'avg_yield': avg_yield,
            'best_batch_id': best.batch_id if best else 'N/A',
            'best_yield': best.yield_value if best else 0,
            'best_batch_cost': best.batch_cost if best else 0,
            'recent_alerts': [],
            'batches': BatchSerializer(batches.order_by('-created_at')[:10], many=True).data,
        })
    except Exception as e:
        return Response({'error': str(e)}, status=500)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def register_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    if not username or not password:
        return Response({'error': 'Username and password required'}, status=400)
    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=400)
    user = User.objects.create_user(username=username, password=password, email=email)
    return Response({'message': 'User created', 'id': user.id})