from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Order

# Create your views here.
    
def trackOrdersAll(request):
    user = request.user
    orders = Order.objects.filter(user=user).order_by("-pk")
    colors = {
        'p':'#FFD700',
        'u':'#4682B4',
        's':'#32CD32',
        'd':'#008000',
        'r':'#FFA500',
        'c':'#FF4500',
    }
    for order in orders:
        order.color = colors[order.status]


    return render(request, 'orders/trackOrderAll.html', {'orders':orders})
