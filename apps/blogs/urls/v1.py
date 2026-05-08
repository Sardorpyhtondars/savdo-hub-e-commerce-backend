from django.urls import path
from apps.blogs.views.blog import BlogListView, BlogDetailView

urlpatterns = [
    path('', BlogListView.as_view(), name='blog-list'),
    path('<uuid:pk>/', BlogDetailView.as_view(), name='blog-detail'),
]