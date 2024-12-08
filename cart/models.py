from django.db import models
from django.contrib.auth.models import User
from store.models import Product

# Create your models here.
class CartQuery(models.Model):
    class QueryChoices(models.TextChoices):
        add = 'a', "Added to Cart"
        remove = 'r', "Removed from Cart"
        append = 'p', "Changed quantity"
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, default='1')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=False)
    date = models.DateTimeField(auto_now=True, auto_now_add=False)
    action = models.CharField(max_length=1, choices=QueryChoices, default='a')
    quantity = models.IntegerField()
    
    def __str__(self):
        user = self.user
        if self.action == 'a' or self.action =='p':
            statement = f"User \t {user.username} \t added to cart, \t {self.quantity} \t of \t {self.product} \t at {self.date}"
        else:
            statement = f"User \t {user.username} \t removed from cart, \t{self.product} \t at {self.date}"
        return statement