from rest_framework import serializers
from apps.blogs.models import Blog


class BlogListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'title', 'short_description', 'image', 'status', 'created_at']


class BlogDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'title', 'short_description', 'body', 'image', 'status', 'created_at']