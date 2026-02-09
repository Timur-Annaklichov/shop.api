from django.db.models import Avg, Count
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Category, Product, Review
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    ReviewSerializer,
    ProductWithReviewsSerializer,
)


# ----------------- CATEGORIES -----------------
@api_view(['GET', 'POST'])
def category_list_api_view(request):
    if request.method == 'GET':
        qs = Category.objects.annotate(products_count=Count('products'))
        data = CategorySerializer(qs, many=True).data
        return Response(data=data)

    serializer = CategorySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)
    return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def category_detail_api_view(request, id):
    try:
        obj = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND, data={'error': 'category not found'})

    if request.method == 'GET':
        obj.products_count = obj.products.count()  # чтобы products_count был и тут
        data = CategorySerializer(obj, many=False).data
        return Response(data=data)

    if request.method == 'PUT':
        serializer = CategorySerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)
        return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ----------------- PRODUCTS -----------------
@api_view(['GET', 'POST'])
def product_list_api_view(request):
    if request.method == 'GET':
        qs = Product.objects.all()
        data = ProductSerializer(qs, many=True).data
        return Response(data=data)

    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)
    return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def product_detail_api_view(request, id):
    try:
        obj = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND, data={'error': 'product not found'})

    if request.method == 'GET':
        data = ProductSerializer(obj, many=False).data
        return Response(data=data)

    if request.method == 'PUT':
        serializer = ProductSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)
        return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ----------------- REVIEWS -----------------
@api_view(['GET', 'POST'])
def review_list_api_view(request):
    if request.method == 'GET':
        qs = Review.objects.all()
        data = ReviewSerializer(qs, many=True).data
        return Response(data=data)

    serializer = ReviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)
    return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def review_detail_api_view(request, id):
    try:
        obj = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND, data={'error': 'review not found'})

    if request.method == 'GET':
        data = ReviewSerializer(obj, many=False).data
        return Response(data=data)

    if request.method == 'PUT':
        serializer = ReviewSerializer(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)
        return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    obj.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# --------- PRODUCTS + REVIEWS + AVG RATING ---------
@api_view(['GET'])
def products_reviews_api_view(request):
    products = Product.objects.prefetch_related('reviews').all()
    products_data = ProductWithReviewsSerializer(products, many=True).data

    rating = Review.objects.aggregate(avg=Avg('stars'))['avg']  # среднее по всем отзывам

    return Response(
        data={
            'rating': rating,
            'products': products_data,
        }
    )
