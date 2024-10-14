from django.shortcuts import render, redirect
from cart.cart import Cart
from django.contrib import messages
from store.models import ProductImages, Product, Profile
from django.utils.safestring import mark_safe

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

def confirmOrder(request):
	# Get the cart
    user = request.user
    if user.is_authenticated:
        profile = Profile.objects.get(user=user)
        cart = Cart(request)
    
        products = cart.get_prods()
        if products:
            print(products)
        else:
            print("Nothing")
            
        quantities = cart.get_quant()
        subtotal = cart.cart_total()
        
        for product in products:
            for key,value in quantities.items():
                if str(key) == str(product.pk):
                    product.quantity = value
                    product.netprice = product.quantity * (product.sale_price if product.is_sale else product.price)

        noOfProducts = 0
        for id,quantity in quantities.items():
            noOfProducts += quantity

        data = {
            'noOfProducts': noOfProducts,
            'deliveryCharge': deliveryCharge(profile.pincode),
            'subtotal' : subtotal,
            'total': subtotal + deliveryCharge(profile.pincode),
        }
        print(data)
        return render(request, "payment/confirmOrder.html", {"products":products, "data":data})
    else:
        messages.error(request, "Please Log-in or Sign up")
        return redirect('login')
    
def confirmPersonalDetails(request):
    user = request.user
    if user.is_authenticated:
        profile = Profile.objects.get(user=user)
        address = mark_safe(f"{profile.address1}<br>{profile.address2}<br>")
        if profile.address3:
            address += mark_safe(f"{profile.address3}<br>")
        address += mark_safe(f"{profile.city}, {profile.state}<br> PIN: {profile.pincode}")
        userInfo = {
            'user': user,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'phone_number': profile.phone,
            'email': user.email,
            'address' : address
        }
        return render(request, 'payment/confirmPersonalDetails.html', {'userinfo':userInfo})
    else:
        messages.error(request, "Please Log-in or Sign up")
        return redirect('login')