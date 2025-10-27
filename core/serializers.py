"""
specific apps serializers
"""

from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    """serializer for product objects"""
    class Meta:
        model = Product
        fields = ['id', 'name','price']
