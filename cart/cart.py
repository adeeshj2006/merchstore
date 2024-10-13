from store.models import Product, Profile, ProductImages

def setProductMainImage(query, index=1):
    for product in query:
        product.main_image = ProductImages.objects.get(product=product, index=index)

class Cart():
    def __init__(self, request):
        self.session = request.session

        self.request = request
        # Get the current session key, if it exists
        cart = self.session.get('session_key')

        # If the user is new --> No session key => Create one
        if 'session_key' not in request.session:
            cart = self.session['session_key'] = {}

        # (!) Cart must be available on all pages
        self.cart = cart
    
    def add(self, product, quantity):
        product_id = str(product.id)
        product_qty = str(quantity)
        
        # if product is already in cart --> update cart
        if product_id in self.cart:
            pass
        else:
            self.cart[product_id] = int(product_qty)
        self.session.modified = True

        # Add to User DB
        if self.request.user.is_authenticated:
            # Get the user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
            
            # Convert django notation to JSON notation -- Don't disturb
            cartReplace = str(self.cart)
            cartReplace = cartReplace.replace("\'", "\"")
            current_user.update(cart=str(cartReplace))

    def db_add(self, product, quantity):
        product_id = str(product)
        product_qty = str(quantity)
		# Logic
        if product_id in self.cart:
            pass
        else:
			#self.cart[product_id] = {'price': str(product.price)}
            self.cart[product_id] = int(product_qty)

        self.session.modified = True

		# Deal with logged in user
        if self.request.user.is_authenticated:
			# Get the current user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
			# Convert {'3':1, '2':4} to {"3":1, "2":4}
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
			# Save carty to the Profile Model
            current_user.update(cart=str(carty))

    def __len__(self):
        return len(self.cart)

    def get_prods(self):
		# Get ids from cart
        product_ids = self.cart.keys()
		# Use ids to lookup products in database model
        products = Product.objects.filter(id__in=product_ids)
        setProductMainImage(products)
		# Return those looked up products
        return products

    def get_quant(self):
        quantities = self.cart
        return quantities
    
    def update(self, product, quantity):
        product_id = str(product)
        product_qty = int(quantity)

        cart = self.cart
        # Update the cart
        cart[product_id] = product_qty
        self.session.modified = True

        # Change DB to save changes
        if self.request.user.is_authenticated:
			# Get the current user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
			# Convert {'3':1, '2':4} to {"3":1, "2":4}
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
			# Save carty to the Profile Model
            current_user.update(cart=str(carty))

        thing = self.cart
        return thing

    def delete(self, product):
        product_id = str(product)
        # Delete from cart
        if product_id in self.cart:
            del self.cart[product_id]

        self.session.modified = True
		# Change DB to save changes
        if self.request.user.is_authenticated:
			# Get the current user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
			# Convert {'3':1, '2':4} to {"3":1, "2":4}
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
			# Save carty to the Profile Model
            current_user.update(cart=str(carty))

    def cart_total(self):
        # Get product IDs
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        quantities = self.cart

        total = 0

        for pdt,qty in quantities.items():
            pdt = int(pdt)
            for product in products:
                if product.id == pdt:
                    if product.is_sale:
                        total += product.sale_price*qty
                    else:
                        total += product.price*qty
                        

        return total
