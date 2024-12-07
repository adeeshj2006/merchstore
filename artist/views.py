from django.urls import reverse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import ArtistSignUpForm, ArtistInfo, addProductForm
from store.models import Profile, ProductImages
from .models import Artist
from store.models import Product
from django.contrib import messages
from django.contrib.auth.models import User
from store.views import setProductMainImage, getuserdata


# Create your views here.
def registerArtist(request):
    form = ArtistSignUpForm()
    if request.method == 'POST':
        form = ArtistSignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']

            # User auto-login
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, "Username is available! Please fill in your details.")
            return redirect('artistInfo')
            
        else:
            if User.objects.filter(username=form.cleaned_data['username']).exists:
                messages.success(request, 'Username is already taken')
            elif User.objects.filter(email = form.cleaned_data['email']):
                messages.success(request, 'Email is already registered. Please login')
                return redirect('login')
            elif form.cleaned_data['password1'] != form.cleaned_data['password2']:
                messages.error(request, "Passwords don't match.")
            else:
                messages.success(request, "There was a problem. Please try again.")
            return redirect('registerArtist')
    else:
        return render(request, 'artist/registerArtist.html', {'form': form})
    
def artistInfo(request):
    if request.user.is_authenticated:
        current_user = Profile.objects.get(user__id=request.user.id)
        form = ArtistInfo(request.POST or None, instance = current_user)
        if request.method == 'POST':
            form = ArtistInfo(request.POST)
            if form.is_valid():
                artist = form.save(commit=False)
                artist.user = request.user  # Ensure the user is set
                artist.save()
                messages.success(request, "Social media links added successfully.")
                return redirect(reverse('artistAdminPanel'))
            else:
                print(form.errors)
                return render(request, 'artist/artistInfo.html', {'user': current_user, 'form': form})
        else:
            return render(request, 'artist/artistInfo.html', {'user':current_user, 'form':form})
    else:
        return redirect('registerArtist')

def artistAdminPanel(request):
    userdata = getuserdata(request)
    user = request.user
    artist = Artist.objects.filter(user=user.id).first() or 0
    if artist:
        maxprice = Product.objects.filter(artist=artist).order_by("-price").first()
        maxprice = int(maxprice.price) if maxprice else 0
        products = Product.objects.filter(artist = artist).order_by("-score")
        if len(products) == 0:
            isProducts = False
        else:
            isProducts = True
        setProductMainImage(products)
            
        data = {
            'maxprice' : maxprice,
            'products' : products,
            'isProducts': isProducts,
        }
        return render(request, 'artist/adminPanel.html', {'user':user, 'artist':artist, 'data':data, 'userdata':userdata})
    messages.error(request, "You cannot access this page.")
    return redirect('home')

def artistHome(request):
    userdata = getuserdata(request)
    user = request.user
    artist = Artist.objects.filter(user=user.id).first() or 0
    if artist:
        maxprice = Product.objects.filter(artist=artist).order_by("-price").first()
        maxprice = int(maxprice.price) if maxprice else 0
        products = Product.objects.filter(artist=artist).order_by("-score")
        if len(products) == 0:
            isProducts = False
        else:
            isProducts = True
        setProductMainImage(products)
            
        data = {
            'maxprice' : maxprice,
            'products' : products,
            'isProducts': isProducts,
        }
        return render(request, 'artist/artistHome.html', {'userdata':userdata, 'user':user, 'data':data, 'artist':artist})
    messages.error(request, "You cannot access this page.")
    return redirect('home')

def addProduct(request):
    userdata = getuserdata(request)
    user = request.user
    artist = Artist.objects.get(user=user.id)
    form = addProductForm()

    if request.method == 'POST':
        form = addProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.keyname = str(product.name).replace(' ', '-')
            product.artist = artist
            product.status = 'u'
            product.save()

            images = request.FILES.getlist('images')
            for index, image in enumerate(images, start=1):
                product_image = ProductImages(product=product, index=index, image=image)
                product_image.save()
            
            messages.success(request, "New Product Added. We'll reach out to you once we approve the product.")

    return render(request, 'artist/addProduct.html', {'form':form, 'userdata':userdata})
