from rest_framework import serializers
from .models import Subscription
from categories.models import Category
from categories.serializers import CategorySerializer  # تأكد إنك عامل ده

class SubscriptionSerializer(serializers.ModelSerializer):
    # للقراءة: يعرض بيانات الكاتيجوري كـ JSON
    category = CategorySerializer(read_only=True)

    # للكتابة: يرسل الـ ID فقط
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        write_only=True,
        source='category',  # عشان يربطها بحقل category في الموديل
        required=False,
        allow_null=True
    )

    class Meta:
        model = Subscription
        fields = [
            'id', 'name', 'price', 'billing_cycle', 'next_payment_date',
            'category', 'category_id', 'user', 'created_at'
        ]
        read_only_fields = ['user', 'created_at']
