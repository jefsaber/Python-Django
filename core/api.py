from rest_framework import viewsets, permissions, pagination, status
from rest_framework.response import Response
from .models import Product, Article
from .serializers import ProductSerializer, ArticleSerializer
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class StandardResultsSetPagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class ProductViewSet(viewsets.ModelViewSet):
    """Product endpoints with pagination."""
    queryset = Product.objects.order_by('-id')
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = StandardResultsSetPagination

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        
        logger.info("A product is added: id=%s name=%s", product.id, product.name)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_update(self, serializer):
        logger.info("Updating product")
        return super().perform_update(serializer)

    def perform_destroy(self, instance):
        logger.info("Deleting product")
        return super().perform_destroy(instance)


class ArticleViewSet(viewsets.ModelViewSet):
    """Full CRUD REST endpoints for Article (similar to Product)."""
    queryset = Article.objects.order_by('-id')
    serializer_class = ArticleSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = StandardResultsSetPagination

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        article = serializer.save()
        
        logger.info("An article is added: id=%s name=%s", article.id, article.name)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_update(self, serializer):
        logger.info("Updating article")
        return super().perform_update(serializer)

    def perform_destroy(self, instance):
        logger.info("Deleting article")
        return super().perform_destroy(instance)
