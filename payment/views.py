from django.shortcuts import render, redirect
from order.models import Order, OrderItem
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
        # print(data)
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
    
def makePayment(request):
    user = request.user
    profile = Profile.objects.get(user=user)
    cart = Cart(request)
    total = cart.cart_total() + deliveryCharge(profile.pincode)
    data = {
        'user' : user,
        'total':total,
    }
    return render(request, 'payment/makePayment.html', {'data': data})

def newOrder(request):
    if request.POST:
        user = request.user
        if user.is_authenticated:
            profile = Profile.objects.get(user=user)
            address = (f"{profile.address1}\n{profile.address2}\n")
            if profile.address3:
                address += (f"{profile.address3}\n")
            address += (f"{profile.city}, {profile.state}\n PIN: {profile.pincode}")
            htmladdress = mark_safe(address.replace('\n', '<br>'))
            cart = Cart(request)
            
            products = cart.get_prods()            
            quantities = cart.get_quant()
            total = cart.cart_total() + deliveryCharge(profile.pincode)
            for product in products:
                for key,value in quantities.items():
                    if str(key) == str(product.pk):
                        product.quantity = value
                        product.netprice = product.quantity * (product.sale_price if product.is_sale else product.price)

            order = Order(
                user = user,
                shipping_address=address,
                amount = deliveryCharge(profile.pincode)
            )
            order.save()

            for product in products:
                orderitem = OrderItem(
                    order = order,
                    product = product,
                    quantity = product.quantity
                )
                orderitem.save()
                product.noOfOrders += 1
                cart.delete(product=product.pk)
            
            order = Order.objects.get(id = order.pk)

            data = {
                'user': user,
                'name': user.first_name + " " + user.last_name,
                'address' : htmladdress,
                'total': total,
                'order': order
            }
            messages.success(request, message=f"Order Placed! Order Number = {order.orderID}")
            return render(request, 'payment/newOrder.html', {'data': data})
        else:
            messages.success(request, message="Please login or register")
            return redirect('login')
    else:
        messages.success(request, message="There was some error.")
        return redirect('home')
