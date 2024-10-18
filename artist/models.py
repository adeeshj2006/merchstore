from django.db import models
from django.contrib.auth.models import User
from store.models import Product

# Create your models here.
class Artist(models.Model): # Influencer / Artist
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    instagramAccount = models.CharField(max_length=150, verbose_name="Instagram Account", blank=True, null=True)
    youtubeChannel = models.CharField(max_length=150, verbose_name="Youtube Channel", blank=True, null=True)
    XHandle = models.CharField(max_length=150, verbose_name="X Handle", blank=True, null=True)
    redditName = models.CharField(max_length=150, verbose_name="Reddit Username", blank=True, null=True)
    facebookID = models.CharField(max_length=150, verbose_name="Facebook Page", blank=True, null=True)
    # password = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username
    
class ArtistProductRelation(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    