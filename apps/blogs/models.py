from django.db import models
from apps.shared.models import BaseModel


class BlogStatus(models.TextChoices):
    PUBLISHED = 'PUBLISHED', 'Published'
    DRAFT = 'DRAFT', 'Draft'
    ARCHIVED = 'ARCHIVED', 'Archived'


class Blog(BaseModel):
    title = models.CharField(max_length=255)
    short_description = models.CharField(max_length=512, blank=True)
    body = models.TextField()
    image = models.ImageField(upload_to='blogs/', null=True, blank=True)
    status = models.CharField(
        max_length=20, choices=BlogStatus.choices,
        default=BlogStatus.DRAFT
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'blogs'
        verbose_name = 'Blog'
        verbose_name_plural = 'Blogs'
        ordering = ['-created_at']