from django.shortcuts import render, redirect
from .models import Product, Category, Profile, ProductImages, SearchQueries
from django.contrib.auth.decorators import user_passes_test
from cart.cart import Cart
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
# from django.contrib.auth.forms import UserCreationForm
# from django import forms
from artist.models import Artist
from .forms import SignUpForm, UpdateUserForm, ChangePasswordForm, UpdateInfoForm
from django.db.models import Q
import json, math, random
from django.urls import reverse
from django.utils import timezone

# def navbar(request):
#     all_products = Product.objects.all()
#     all_categories = Category.objects.all()


def getuserdata(request):
    user = request.user
    if user.is_authenticated:
        isArtist = Artist.objects.filter(user=user) or 0
        isSuper = user.is_superuser
    else:
        isArtist = False
        isSuper = False


    userdata = {
        'user': user,
        'isArtist' : isArtist,
        'isSuper': isSuper

    }
    return userdata
def setScore(queryset=Product.objects.all()):
    for product in queryset:
        # Parameters
        alpha = 0.1        # Views
        beta = 0.5         # Discount
        gamma = 0.2        # Limited Stock
        delta = 0.03        # Rating
        epsilon = 0.001     # Price Deviation
        zeta = 0.02         # CTR
        eta = 0.01          # Searches
        kappa = 0.5         # productDate
        pOpt = int((500+750)/2)  # Optimum Price
        optimumDays = 30    # For how many days to give newness boost
        
        # Averages
        ratingSum = noOfRatingsSum = counter = 0.0
        for prod in Product.objects.all():
            ratingSum += float(prod.rating)
            noOfRatingsSum += prod.noOfRatings
            counter += 1
        
        ratingAvg = ratingSum/counter
        noOfRatingsAvg = noOfRatingsSum/counter

        # Product Values
        views = product.views
        discount = product.discount
        limitedStock = 1 if product.is_limited_drop else 0
        rating = product.rating
        # noOfRatings = product.noOfRatings
        price = float(product.sale_price) if product.is_sale else float(product.price)
        priceDeviation = float((price - pOpt)/pOpt)
        loads = product.loads
        ctr = float(views/loads)*100
        searches = product.searches
        today = timezone.now().date()
        productDate = product.date
        dateDifference = (today - productDate).days

        newnessFactor = 1+kappa*(1-dateDifference/optimumDays) if dateDifference<optimumDays else 1

        power = (alpha * math.log10(1+views)) + (beta*discount) + (gamma*limitedStock) + (delta*math.pow(rating, 2)) - (epsilon*(priceDeviation**2)) + (zeta*math.log10(1+ctr)) + (eta*math.log10(searches+1))

        
        Score = (100*(1-math.exp(-power))*(newnessFactor))*(1+random.uniform(-0.05, 0.05))

        product.score = max(0, min(Score,100))
        # sizes = Size.objects.get(size='S')
        # product.sizes.add(sizes)
        try:
            product.save()
        except Exception as e:
            print(f"Error saving product ID {product.id}: {e}")
def setProductMainImage(queryset, index=1):
    for product in queryset:
        product.main_image = ProductImages.objects.get(product=product, index=index)
def increaseLoads(queryset):
    for product in queryset:
        product.updateLoadCount()
def is_admin(user):
    return user.is_superuser
def notYet(request):
    return render(request, 'notYet.html', {})

def home(request):
    userdata = getuserdata(request)
    if userdata['isArtist']:
        return redirect('artistHome')
    # elif userdata['isSuper']:
    #     return redirect('admin-home')
    allProducts = Product.objects.all()
    setScore()

    bestPicks = allProducts.order_by("-score", "-views", "pk")[:4]
    mostViewed = allProducts.order_by("-views", "-score", "pk")[:4]
    bestDeals = allProducts.order_by("-discount", "pk")[:4]
    limitedDrops = allProducts.filter(is_limited_drop=True).order_by("-score")[:4]
    newestProds = allProducts.order_by("-date", "-score")[:4]

    data = {
        "Best Picks": bestPicks,
        "Most Viewed": mostViewed,
        "Best Deals": bestDeals,
        "Limited Drops": limitedDrops,
        "Latest": newestProds
    }
    for name, queryset in data.items():
        increaseLoads(queryset)
        setProductMainImage(queryset)


    return render(request, 'home.html', {'data':data, 'userdata':userdata})

def search(request):
    setScore()
    if request.method=="GET":
        searched = request.GET['searched']
        
        if searched == "":
            return redirect('home')    

        # Add Search to DB
        user = request.user if request.user.is_authenticated else User.objects.get(id=1)
        searchQuery = SearchQueries(query = searched, user = user)
        searchQuery.save()
        
        # Search for products
        foundProducts = True
        products = Product.objects.filter(Q(name__icontains=searched) | Q(description__icontains=searched)).order_by("-score")
        setProductMainImage(products)
        for product in products:
            Product.updateSearchCount(product)
        if not products:
            foundProducts = False
        userdata = getuserdata(request)

        return render(request, 'search.html', {'searched':searched, 'products':products, 'foundProducts':foundProducts, 'userdata':userdata})
    else:
        return redirect('home')

def discover(request):
    userdata = getuserdata(request)
    setScore()
    return render(request, 'discover.html', {'userdata':userdata})

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "You have been logged in successfully!")

            # Do some shopping cart stuff
            current_user = Profile.objects.get(user__id=request.user.id)
			# Get their saved cart from database
            saved_cart = current_user.cart
			# Convert database string to python dictionary
            if saved_cart:
				# Convert to dictionary using JSON
                converted_cart = json.loads(saved_cart)
                cart = Cart(request)
				# Loop thru the cart and add the items from the database
                for key,value in converted_cart.items():
                    cart.db_add(product=key, quantity=value)
            # isArtist = True if Artist.objects.get(user=user) else False
            # if isArtist:
            #     return redirect(reverse('artistAdminPanel', args=[username]))
            return redirect('home')
        else:
            messages.success(request, "There was some error. Please try again.")
            return redirect('login')
    return render(request, 'login.html')

def register_user(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']

            # User auto-login
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, "Username is available! Please fill in your details.")
            return redirect('update_info')
        else:
            if User.objects.exists(username=form.cleaned_data['username']):
                messages.success(request, 'Username is already taken')
            elif User.objects.filter(email = form.cleaned_data['email']):
                messages.success(request, 'Email is already registered. Please login')
                return redirect('login')
            elif form.cleaned_data['password1'] != form.cleaned_data['password2']:
                messages.error(request, "Passwords don't match.")    
            else:
                messages.success(request, "There was a problem. Please try again.")
            return redirect('register')
    else:
        return render(request, 'register.html', {'form': form})
'''def register_influencer(request):
    pass
'''

def logout_user(request):
    logout(request)
    messages.success(request, "You have been logged out!")
    return redirect('home')

def product(request, keyname):
    userdata = getuserdata(request)
    setScore()
    product = Product.objects.get(keyname = keyname)
    images = ProductImages.objects.filter(product = product).order_by("index")
    Product.updateViewsCount(product)
    product.star_ratings = {
        "full_stars": ['*'] * int(product.rating),
        "half_stars": ['*'] * (1 if (product.rating - int(product.rating)) >= 0.5 else 0),
        "empty_stars": ['*'] * (5 - (int(product.rating)) - (1 if ((product.rating - int(product.rating)) >= 0.5) else 0))
    }
    product.maxQ = range(1, product.maxQuantityPerOrder+1)
    return render(request, 'product.html', {'product':product, 'pdt_images':images, 'userdata':userdata})

def category(request, keyname):
    setScore()
    try:
        userdata = getuserdata(request)
        categories = Category.objects.all()
        category = Category.objects.get(keyname = keyname)
        products = Product.objects.filter(category=category)
        increaseLoads(products)
        setProductMainImage(products)
        return render(request, 'category.html', {'products':products, 'category':category, 'categories':categories,'userdata':userdata})
    except:
        messages.success(request, "Category does not exist!")
        return redirect('home')
    
def category_summary(request):
    userdata = getuserdata(request)
    categories = Category.objects.all()
    return render(request, 'category_summary.html', {'categories':categories, 'userdata':userdata})

def update_profile(request):
    if request.user.is_authenticated:
        userdata = getuserdata(request)
        current_user = User.objects.get(id = request.user.id)
        user_form = UpdateUserForm(request.POST or None, instance = current_user)

        if user_form.is_valid():
            user_form.save()
            login(request, current_user)
            messages.success(request, "Profile has been updated!")
            return redirect('home')
        return render(request, 'update_profile.html', {'user_form':user_form, 'userdata':userdata})
    else:
        messages.success(request, "You must be logged in to view this page.")
        return redirect('home')
    
def update_password(request):
    if request.user.is_authenticated:
        current_user = request.user
        
        if request.method == 'POST':
            form = ChangePasswordForm(current_user, request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Your password has been updated!")
                login(request, current_user)
                return redirect("home")
            else:
                for error in list(form.errors.values()):
                    messages.error(request, error)
                return redirect("update_password")


        else:
            userdata = getuserdata(request)
            context = {'form': ChangePasswordForm(current_user), 'userdata':userdata}
            return render(request, 'update_password.html', context)
    else:
        messages.success(request, "You are not logged in!")
        return redirect("home")
    
def update_info(request):
    if request.user.is_authenticated:
        current_user = Profile.objects.get(user__id=request.user.id)
        form = UpdateInfoForm(request.POST or None, instance = current_user)
        userdata = getuserdata(request)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile is complete!")
            return redirect('home')
        return render(request, 'update_info.html', {'form':form, 'userdata':userdata})
    else:
        messages.success(request, "You must be logged in to view this page.")
        return redirect('home')

    '''
    if request.user.is_authenticated:
		# Get Current User
		current_user = Profile.objects.get(user__id=request.user.id)
		# Get Current User's Shipping Info
		shipping_user = ShippingAddress.objects.get(user__id=request.user.id)
		
		# Get original User Form
		form = UserInfoForm(request.POST or None, instance=current_user)
		# Get User's Shipping Form
		shipping_form = ShippingForm(request.POST or None, instance=shipping_user)		
		if form.is_valid() or shipping_form.is_valid():
			# Save original form
			form.save()
			# Save shipping form
			shipping_form.save()

			messages.success(request, "Your Info Has Been Updated!!")
			return redirect('home')
		return render(request, "update_info.html", {'form':form, 'shipping_form':shipping_form})

    '''