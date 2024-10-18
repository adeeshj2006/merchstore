from django import forms
from django.contrib.auth.models import User
from .models import Artist
from django.contrib.auth.forms import UserCreationForm

class ArtistSignUpForm(UserCreationForm):
    email = forms.EmailField(label="", widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Email Address'}))
    first_name = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'First Name'}))
    last_name = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Last Name'}))

    class Meta:
        model = User
        fields = ('username'.lower(),  'first_name', 'last_name', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super(ArtistSignUpForm, self).__init__(*args, **kwargs)

        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['username'].widget.attrs['placeholder'] = 'User Name'
        self.fields['username'].label = ''
        self.fields['username'].help_text = '<span style="display:none;" class="form-text text-muted"><small>Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.</small></span>'

        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['placeholder'] = 'Password'
        self.fields['password1'].label = ''
        self.fields['password1'].help_text = '<ul style="text-align: left;" class="form-text text-muted small"><li>Your password can\'t be too similar to your other personal information.</li><li>Your password must contain at least 8 characters.</li><li>Your password can\'t be a commonly used password.</li><li>Your password can\'t be entirely numeric.</li></ul>'

        self.fields['password2'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['placeholder'] = 'Confirm Password'
        self.fields['password2'].label = ''
        self.fields['password2'].help_text = '<span class="form-text text-muted"><small>Enter the same password as before, for verification.</small></span>'
        
        if 'usable_password' in self.fields:
            del self.fields['usable_password']

class ArtistInfo(forms.ModelForm):
    instagramAccount = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.instagram.com/username/'}))
    youtubeChannel = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.youbube.com/@username/'}))
    XHandle = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.x.com/username/'}))
    redditName = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.reddit.com/user/username/'}))
    facebookID = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.facebook.com/username/'}))
    
    class Meta:
        model = Artist
        fields = ['user', 'instagramAccount', 'youtubeChannel', 'XHandle', 'redditName', 'facebookID']
    
    def __init__(self, *args, **kwargs):
        request = kwargs.pop('request', None)  # Pop the request
        super().__init__(*args, **kwargs)
        if request and request.user.is_authenticated:
            self.fields['user'].initial = request.user
            print(self.fields['user'])
            self.fields['user'].widget = forms.HiddenInput()