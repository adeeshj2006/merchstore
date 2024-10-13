from django.db import models
from django.contrib.auth.models import User
from store.models import Product, Profile

class ShippingAddress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        verbose_name_plural = "Shipping Addresses"

    def __str__(self):
        return self.user
    
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    shipping_address = models.TextField(max_length=500, editable=False)
    amount = models.DecimalField(max_digits=8, decimal_places=2, editable=False, default=0)
    date = models.DateField(auto_now_add=True)
    isCancelled = models.BooleanField(default=False)
    isReturned = models.BooleanField(default=False)
    def __str__(self):
        return f'Order - {str(self.id)} => {str(self.amount)}'
    def save(self, *args, **kwargs):
        profile = Profile.objects.get(user=self.user)
        address = f"{self.user.first_name} {self.user.last_name}\n{profile.address1}\n{profile.address2}\n"
        if profile.address3:
            address += f"{profile.address3}\n"
        address += f"{profile.city}, {profile.state}\n PIN: {profile.pincode}\nPhone: {profile.phone}"

        super().save(*args, **kwargs)

        self.shipping_address = address
        orders = OrderItem.objects.filter(order=self)
        if orders:
            for order in orders:
                self.amount += order.price
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    quantity = models.PositiveSmallIntegerField(default=1)
    price = models.IntegerField(editable=False)

    def __str__(self):
        return f'{str(self.order.pk)} - {self.product.name} x {self.quantity}'
    
    def save(self, *args, **kwargs):
        self.price = self.product.price * self.quantity
        super().save(*args, **kwargs)

