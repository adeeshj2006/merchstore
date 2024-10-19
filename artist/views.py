from django.shortcuts import render, redirect
from store.forms import SignUpForm
from django.contrib.auth import authenticate, login, logout
from .forms import ArtistSignUpForm, ArtistInfo
from store.models import Profile
from .models import Artist
from django.contrib import messages
from django.contrib.auth.models import User


# Create your views here.
def registerArtist(request):
    form = ArtistSignUpForm()
    if request.method == 'POST':
        form = ArtistSignUpForm(request.POST)
        if form.is_valid():
            print(form)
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
                return redirect('artistAdminPanel')
            else:
                print(form.errors)
                return render(request, 'artist/artistInfo.html', {'user': current_user, 'form': form})
        else:
            return render(request, 'artist/artistInfo.html', {'user':current_user, 'form':form})
    else:
        return redirect('registerArtist')

def artistAdminPanel(request):
    user = request.user
    artist = Artist.objects.get(user=user.id)
    return render(request, 'artist/adminPanel.html', {'user':user, 'artist':artist})