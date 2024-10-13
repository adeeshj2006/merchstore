from django.shortcuts import render
from cart.cart import Cart
from django.contrib.auth.models import User
from .models import Profile

def deliveryCharge(pincode):
    p = str(pincode)[0]
    deliveryChargeDict = {
        '1' : 50,
        '2' : 50,
        '3' : 35,
        '4' : 35,
        '5' : 20,
        '6' : 20,
        '7' : 70,
        '8' : 40,
        '9' : 20
    }
    return deliveryChargeDict[p]

def payment_success(request):
    return render(request, 'payment/payment_success.html', {})

def checkout(request):
	# Get the cart
    user = request.user
    profile = Profile.objects.get(user=user)
    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quant()
    subtotal = cart.cart_total()
    noOfProducts = 0
    for id,quantity in quantities.items():
        noOfProducts += quantity

    data = {
        'noOfProducts': noOfProducts,
        'deliveryCharge': deliveryCharge(profile.pincode)
    }
    print(data['deliveryCharge'])
    
    return render(request, "payment/checkout.html", {"cart_products":cart_products, "quantities":quantities, "subtotal":subtotal, "data":data})
