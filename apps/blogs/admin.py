from django.contrib import admin
from apps.blogs.models import Blog


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['title', 'body']
    list_editable = ['status']