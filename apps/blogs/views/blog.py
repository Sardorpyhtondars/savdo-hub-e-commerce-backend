from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from apps.blogs.models import Blog, BlogStatus
from apps.blogs.serializers.blog import BlogListSerializer, BlogDetailSerializer


class BlogListView(ListAPIView):
    serializer_class = BlogListSerializer
    permission_classes = [AllowAny]
    queryset = Blog.objects.filter(status=BlogStatus.PUBLISHED)


class BlogDetailView(RetrieveAPIView):
    serializer_class = BlogDetailSerializer
    permission_classes = [AllowAny]
    queryset = Blog.objects.filter(status=BlogStatus.PUBLISHED)