from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Category, Product, Review
from .serializers import CategorySerializer, ProductSerializer, ReviewSerializer


# -------- Categories --------
@api_view(['GET'])
def category_list_api_view(request):
    qs = Category.objects.all()
    data = CategorySerializer(qs, many=True).data
    return Response(data=data)


@api_view(['GET'])
def category_detail_api_view(request, id):
    try:
        obj = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND, data={'error': 'category not found'})
    data = CategorySerializer(obj, many=False).data
    return Response(data=data)


# -------- Products --------
@api_view(['GET'])
def product_list_api_view(request):
    qs = Product.objects.all()
    data = ProductSerializer(qs, many=True).data
    return Response(data=data)


@api_view(['GET'])
def product_detail_api_view(request, id):
    try:
        obj = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND, data={'error': 'product not found'})
    data = ProductSerializer(obj, many=False).data
    return Response(data=data)


# -------- Reviews --------
@api_view(['GET'])
def review_list_api_view(request):
    qs = Review.objects.all()
    data = ReviewSerializer(qs, many=True).data
    return Response(data=data)


@api_view(['GET'])
def review_detail_api_view(request, id):
    try:
        obj = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND, data={'error': 'review not found'})
    data = ReviewSerializer(obj, many=False).data
    return Response(data=data)
