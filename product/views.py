from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status 
from product.models import Product, Review, Category
from .serializers import ProductListSer, ProductDetailSer, CategoryListSer, CategoryDetailSer, ReviewListSer, ReviewDetailtSer, ProductWithReviewsSerializer, ReviewForProductSerializer


from product.models import Product, Review, Category
from .serializers import (
    ProductListSer, ProductDetailSer,
    CategoryListSer, CategoryDetailSer,
    ReviewListSer, ReviewDetailtSer,
    ProductWithReviewsSerializer
)


# GET all / POST create
@api_view(["GET", "POST"])
def products_list_api_view(request):
    if request.method == "GET":
        products = Product.objects.all()
        data = ProductListSer(products, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    # POST
    title = request.data.get("title")
    description = request.data.get("description")
    price = request.data.get("price")
    category_id = request.data.get("category_id")

    product = Product.objects.create(
        title=title,
        description=description,
        price=price,
        category_id=category_id
    )
    return Response(ProductDetailSer(product).data, status=status.HTTP_201_CREATED)


# GET one / PUT update / DELETE
@api_view(["GET", "PUT", "DELETE"])
def products_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response({"detail": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        data = ProductDetailSer(product).data
        return Response(data=data, status=status.HTTP_200_OK)

    if request.method == "PUT":
        # обновляем только то, что пришло
        if "title" in request.data:
            product.title = request.data.get("title")
        if "description" in request.data:
            product.description = request.data.get("description")
        if "price" in request.data:
            product.price = request.data.get("price")
        if "category_id" in request.data:
            product.category_id = request.data.get("category_id")

        product.save()
        return Response(ProductDetailSer(product).data, status=status.HTTP_200_OK)

    # DELETE
    product.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# GET all / POST create
@api_view(["GET", "POST"])
def category_list_api_view(request):
    if request.method == "GET":
        categories = Category.objects.all()
        data = CategoryListSer(categories, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    name = request.data.get("name")
    category = Category.objects.create(name=name)
    return Response(CategoryDetailSer(category).data, status=status.HTTP_201_CREATED)


# GET one / PUT update / DELETE
@api_view(["GET", "PUT", "DELETE"])
def category_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response({"detail": "Category not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        data = CategoryDetailSer(category).data
        return Response(data=data, status=status.HTTP_200_OK)

    if request.method == "PUT":
        if "name" in request.data:
            category.name = request.data.get("name")
        category.save()
        return Response(CategoryDetailSer(category).data, status=status.HTTP_200_OK)

    category.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# GET all / POST create
@api_view(["GET", "POST"])
def review_list_api_view(request):
    if request.method == "GET":
        reviews = Review.objects.all()
        data = ReviewListSer(reviews, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    text = request.data.get("text")
    stars = request.data.get("stars")
    product_id = request.data.get("product_id")

    review = Review.objects.create(
        text=text,
        stars=stars,
        product_id=product_id
    )
    return Response(ReviewDetailtSer(review).data, status=status.HTTP_201_CREATED)


# GET one / PUT update / DELETE
@api_view(["GET", "PUT", "DELETE"])
def review_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response({"detail": "Review not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        data = ReviewDetailtSer(review).data
        return Response(data=data, status=status.HTTP_200_OK)

    if request.method == "PUT":
        if "text" in request.data:
            review.text = request.data.get("text")
        if "stars" in request.data:
            review.stars = request.data.get("stars")
        if "product_id" in request.data:
            review.product_id = request.data.get("product_id")

        review.save()
        return Response(ReviewDetailtSer(review).data, status=status.HTTP_200_OK)

    review.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# Products with reviews + average_rating (SerializerMethodField внутри serializer)
@api_view(["GET"])
def products_with_reviews_api_view(request):
    products = Product.objects.prefetch_related("reviews").all()
    serializer = ProductWithReviewsSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
