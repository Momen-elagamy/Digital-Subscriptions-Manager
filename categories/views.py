from rest_framework import viewsets, permissions
from .models import Category
from .serializers import CategorySerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from subscriptions.models import Subscription
from categories.models import Category
from django.db.models import Count, Sum
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

    # 🔎 دعم البحث والفلترة
    filterset_fields = ['name']
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['name']

    # 🔐 جلب الكاتيجوريز الخاصة بالمستخدم الحالي
    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

    # ✅ حفظ الكاتيجوري وربطها بالمستخدم الحالي
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get(self, request):
        user = request.user

        stats = (
            Subscription.objects.filter(user=user)
            .values('category__name')
            .annotate(
                total=Count('id'),
                total_price=Sum('price')
            )
        )

        return Response(stats)