from django.urls import path, include

app_name = 'v1'

urlpatterns = [
    path('users/', include('apps.users.urls.v1')),
    path('products/', include('apps.products.urls.v1')),
    path('orders/', include('apps.orders.urls.v1')),
    path('blogs/', include('apps.blogs.urls.v1')),
]