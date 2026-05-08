from django.urls import path

from apps.orders.views.dispatcher import DispatcherOrderListView, DispatcherOrderUpdateView
from apps.orders.views.order import OrderCreateView, OrderListView

urlpatterns = [
    path('', OrderListView.as_view(), name='order-list'),
    path('create/', OrderCreateView.as_view(), name='order-create'),
    path('dispatcher/', DispatcherOrderListView.as_view(), name='dispatcher-orders'),
    path('dispatcher/<int:pk>/', DispatcherOrderUpdateView.as_view(), name='dispatcher-order-update'),
]