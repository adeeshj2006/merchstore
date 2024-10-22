from django import forms
from django.forms import modelformset_factory
from django.contrib.auth.models import User
from .models import Artist
from store.models import Category, Product, Tag, ProductImages
from django.contrib.auth.forms import UserCreationForm
from .widgets import TagSelectWidget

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
    instagramAccount = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.instagram.com/username/'}), required=False)
    youtubeChannel = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.youbube.com/@username/'}), required=False)
    XHandle = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.x.com/username/'}), required=False)
    redditName = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.reddit.com/r/subreddit/'}), required=False)
    facebookID = forms.CharField(label='', max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'https://www.facebook.com/username/'}), required=False)
    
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

class addProductForm(forms.ModelForm):
    name = forms.CharField(label='', max_length=100, required=True, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':"Name of the Product"}))
    price = forms.IntegerField(label='', required=True, min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Estimated Price of Product'}),)
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),  # Fetch all available categories
        widget=forms.Select(attrs={'class': 'form-control'}),  # You can add CSS classes if needed
        label="",
        empty_label="Select Category"  # This sets your custom default value
    )
    description = forms.CharField(
        max_length=1000,
        widget=forms.Textarea(attrs={
            'class': 'form-control',  # Add the Bootstrap form-control class
            'placeholder': 'Description',  # Placeholder text
            'style': 'max-height: 60vh; min-height: 30vh; height: 10rem;'
        }),
        label='',  # No label
        required=False,  # Set to True if you want it to be a required field
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),  # Get all tags for the queryset
        widget=TagSelectWidget(),  # Use your custom widget
        required=False,  # Set to True if you want to make it mandatory
        label=''
    )

    class Meta:
        model = Product
        fields = ['name', 'price', 'category', 'description', 'tags']
        widgets = {'tags': TagSelectWidget(),}
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['tags'].choices = [(tag.id, f'{tag.get_type_display()} > {tag.name}') for tag in Tag.objects.all()]
