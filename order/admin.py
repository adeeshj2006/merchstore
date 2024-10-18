from django.contrib import admin
from .models import Order, OrderItem
# Register your models here.
admin.site.register(Order)
admin.site.register(OrderItem)

class OrderItemInline(admin.StackedInline):
    model = OrderItem
    extra = 0

# Extend the Order model


class OrderAdmin(admin.ModelAdmin):
    model = Order
    readonly_fields = ['date']
    inlines = [OrderItemInline]

admin.site.unregister(Order)
admin.site.register(Order, OrderAdmin)
