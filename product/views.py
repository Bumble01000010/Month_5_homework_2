from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Category, Product, Review
from .serializers import (CategorySerializer,
                          CategoryDetailSerializer,
                          ProductSerializer,
                          ProductDetailSerializer,
                          ReviewSerializer,
                          ReviewDetailSerializer)

@api_view(['GET'])
def category_list_api_view(requst):
    category = Category.objects.all()

    data = CategorySerializer(category, many=True).data

    return Response(
        status=status.HTTP_200_OK,
        data=data
    )

@api_view(['GET'])
def category_detail_api_view(requst, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    data = CategoryDetailSerializer(category, many=False).data

    return Response(
        data=data
    )



@api_view(['GET'])
def product_list_api_view(requst):
    product = Product.objects.all()

    data = ProductSerializer(product, many=True).data

    return Response(
        status=status.HTTP_200_OK,
        data=data
    )

@api_view(['GET'])
def product_detail_api_view(requst, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    data = ProductDetailSerializer(product, many=False).data

    return Response(
        data=data
    )



@api_view(['GET'])
def review_list_api_view(requst):
    review = Review.objects.all()

    data = ReviewSerializer(review, many=True).data

    return Response(
        status=status.HTTP_200_OK,
        data=data
    )

@api_view(['GET'])
def review_detail_api_view(requst, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    data = ReviewDetailSerializer(review, many=False).data

    return Response(
        data=data
    )