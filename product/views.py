from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from product.models import Product,Category,Review,ProductImage
from django.db.models import Count
from product.serializers import ProductSerializer,CategorySerializer,ReviewSerializer,ProductImageSerializer
from rest_framework.views import APIView
from rest_framework.mixins import CreateModelMixin , ListModelMixin
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from product.filters import ProductFilter
from rest_framework.filters import SearchFilter,OrderingFilter
from product.paginations import DefaultPagination
from rest_framework.permissions import DjangoModelPermissions
from api.permissions import IsAdminOrReadOnly,FullDjangoModelPermission
from product.permission import IsReviewAuthorOrReadOnly
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi



class ProductViewset(ModelViewSet):
    """
    API endpoint managing products in the e-commerce store
    - Allows authenticated admin to create, update, and delete products
    - Allows user to browse and filter product
    - Support searching by name, description and category
    - Support ordering by price and updated_at
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_class = ProductFilter
    pagination_class = DefaultPagination
    search_fields = ['name','description','category__name']
    ordering_fields = ['price','updated_at']
    permission_classes = [IsAdminOrReadOnly]

    @swagger_auto_schema(
            operation_summary="Retrive a list of product"
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_summary="Create a product by admin"
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
   


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.annotate(product_count=Count('products')).all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]

class ReviewViewSet(ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [IsReviewAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def perform_update(self, serializer):
        serializer.save(user = self.request.user)
    
    def get_queryset(self):
        return Review.objects.filter(product_id =self.kwargs.get('product_pk') )

    def get_serializer_context(self):
        return {'product_id' : self.kwargs.get('product_pk')}

class ProductImageViewSet(ModelViewSet):
    serializer_class = ProductImageSerializer

    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        return ProductImage.objects.filter(product_id=self.kwargs.get('product_pk'))
    def perform_create(self, serializer):
        product=get_object_or_404(Product,pk=self.kwargs.get('product_pk'))
        serializer.save(product=product)
