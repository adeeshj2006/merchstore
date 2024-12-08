from django.shortcuts import render
from .cart import Cart
from .models import CartQuery
from store.models import Product
from django.http import JsonResponse
from django.contrib import messages
from django.db import transaction

from django.contrib import messages
from django.http import JsonResponse

def cart_add(request):
    # Get the cart
    cart = Cart(request)

    # Check for POST request
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))  # Get product id
        product_qty = int(request.POST.get('product_qty'))  # Get product quantity

        try:
            # Lookup product in DB
            product = Product.objects.get(id=product_id)
            product.updateProductCartCount()
            cart.add(product=product, quantity=product_qty)
            query = CartQuery(user=request.user, product=product, action='a', quantity=product_qty)
            query.save()

            # Set the success message
            messages.success(request, "Product added to the cart!")

        except Product.DoesNotExist:
            messages.error(request, "Product not found.")
        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")

        # Prepare the response with cart quantity and messages
        cart_quantity = cart.__len__()
        messages_list = [str(message) for message in messages.get_messages(request)]
        response = JsonResponse({'qty': cart_quantity, 'messages': messages_list})

        return response

def cart_summary(request):
	# Get the cart
    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quant()
    # print(quantities)
    
    noOfProducts = 0
    for id,quantity in quantities.items():
        noOfProducts += quantity

    data = {
        'noOfProducts': noOfProducts
    }

    totals = cart.cart_total()
    return render(request, "cart_summary.html", {"cart_products":cart_products, "quantities":quantities, "total":totals, "data":data})

def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        # Get Stuff
        product_id = int(request.POST.get('product_id'))
        # Call delete fn
        cart.delete(product=product_id)
        query = CartQuery(user=request.user, product=Product.objects.get(id=product_id), action='r', quantity=0)
        query.save()
        response = JsonResponse({'product':product_id})
        messages.success(request, ("Product removed from the cart!"))
        return response

def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        # Get Stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        query = CartQuery(user=request.user, product=Product.objects.get(id=product_id), action='a', quantity=product_qty)
        query.save()
        cart.update(product=product_id, quantity=product_qty)
        response = JsonResponse({'qty':product_qty})
        messages.success(request, ("Cart has been updated!"))
        return response
