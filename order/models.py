import random
from django.db import models
from django.contrib.auth.models import User
from store.models import Product, Profile

class Order(models.Model):
    class status_choices(models.TextChoices):
        underprintitg = "p", "Being Printed"
        underprocessing = "u", "Under Processing"
        dispatched = "s", "Dispatched"
        delivered = "d", "Delivered"
        returned = "r", "Returned"
        canceled = "c", "Canceled"
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    orderID = models.CharField(verbose_name="Order ID", max_length=10, unique=True, blank=True, null=True)
    shipping_address = models.TextField(max_length=500)
    amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    date = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=1, choices=status_choices.choices, default='u')
    isCancelled = models.BooleanField(default=False)
    isReturned = models.BooleanField(default=False)
    def __str__(self):
        return f'Order - {str(self.orderID)} => {str(self.amount)}'
    
    def generate_unique_id(self):
        orderID = str(random.randint(1000000000, 9999999999))
        while Order.objects.filter(orderID=orderID).exists():
            orderID = str(random.randint(1000000000, 9999999999))  # Regenerate if not unique
        return orderID
    
    def save(self, *args, **kwargs):
        if not self.orderID:
            self.orderID = self.generate_unique_id()
        super().save(*args, **kwargs)
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)  # Ensure this line is present
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)
    price = models.PositiveIntegerField(editable=False, default=0)
    date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{str(self.order.pk)} - {self.product.name} x {self.quantity}'

    def save(self, *args, **kwargs):
        self.price = self.quantity * (self.product.sale_price if self.product.is_sale else self.product.price)
        order = Order.objects.get(id=self.order.pk)
        order.amount += self.price
        order.save()
        super().save(*args, **kwargs)