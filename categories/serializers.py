from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'user']
        read_only_fields = ['user']  # عشان ميطلبش منك تبعت اليوزر
    def validate_name(self, value):
        user = self.context['request'].user
        if Category.objects.filter(name=value, user=user).exists():
            raise serializers.ValidationError("You already have a category with this name.")
        return value
