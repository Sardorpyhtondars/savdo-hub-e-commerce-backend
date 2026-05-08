from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from apps.products.models import Product, ProductCategory
from apps.products.serializers.product import ProductListSerializer, ProductCategorySerializer


class ProductListView(ListAPIView):
    serializer_class = ProductListSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True).select_related('category').prefetch_related('images')
        category = self.request.query_params.get('category')
        search = self.request.query_params.get('search')
        if category:
            queryset = queryset.filter(category__id=category)
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset


class ProductDetailView(RetrieveAPIView):
    serializer_class = ProductListSerializer
    permission_classes = [AllowAny]
    queryset = Product.objects.filter(is_active=True)


class CategoryListView(ListAPIView):
    serializer_class = ProductCategorySerializer
    permission_classes = [AllowAny]
    queryset = ProductCategory.objects.filter(is_active=True)