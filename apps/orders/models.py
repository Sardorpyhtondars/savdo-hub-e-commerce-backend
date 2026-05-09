from django.db import models
from apps.shared.models import BaseModel
from apps.users.models.users import User
from apps.products.models import Product


class OrderStatus(models.TextChoices):
    JUST_PLACED = 'JUST_PLACED', 'Just Placed'
    PENDING = 'PENDING', 'Pending'
    ASSIGNED = 'ASSIGNED', 'Assigned'
    ON_THE_WAY = 'ON_THE_WAY', 'On the Way'
    DELIVERED = 'DELIVERED', 'Delivered'
    CANCELLED = 'CANCELLED', 'Cancelled'


class Order(BaseModel):
    user = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name='orders'
    )
    status = models.CharField(
        max_length=20, choices=OrderStatus.choices,
        default=OrderStatus.JUST_PLACED
    )
    address = models.TextField()
    note = models.TextField(blank=True)
    total_price = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    assigned_to = models.CharField(max_length=255, blank=True, default='')

    def __str__(self):
        return f"Order #{self.id} — {self.user}"

    class Meta:
        db_table = 'orders'
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ['-created_at']


class OrderItem(BaseModel):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name='items'
    )
    product = models.ForeignKey(
        Product, on_delete=models.PROTECT, related_name='order_items'
    )
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=15, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} x{self.quantity}"

    class Meta:
        db_table = 'order_items'