from .cart import Cart

# Create context processor
def cart(request):
    # Return data from cart
    return {'cart': Cart(request)}