from rest_framework import serializers
from .models import Category, Product, Review


# --------- CATEGORY ---------
class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ('id', 'name', 'products_count')


# --------- REVIEW ---------
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ('id', 'text', 'stars', 'product')


# --------- PRODUCT (обычный) ---------
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('id', 'title', 'description', 'price', 'category')


# --------- PRODUCT + REVIEWS ---------
class ProductWithReviewsSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = (
            'id',
            'title',
            'description',
            'price',
            'category',
            'reviews',
        )
