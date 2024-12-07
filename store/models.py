from django.db import models, transaction
from django.contrib.auth.models import User, AbstractUser, Group, Permission
from django.db.models.signals import post_save
from artist.models import Artist

class Category(models.Model): # Categories of Products
    name = models.CharField(max_length=50)
    keyname = models.CharField(max_length=100, default="")
    image = models.ImageField(upload_to='uploads/category/', default='')
    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'categories'

class Customer(models.Model): # Customers
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=12)
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Profile(models.Model): # Customer Profile
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_modified = models.DateTimeField(User, auto_now=True)
    phone = models.CharField(max_length=12, blank=True, default='', null=False)
    address1 = models.CharField(max_length=200, blank=True, default='', null=False)
    address2 = models.CharField(max_length=200, blank=True, default='', null=False)
    address3 = models.CharField(max_length=200, blank=True, null=True, default='')
    city = models.CharField(max_length=50, blank=True, default='', null=False)
    state = models.CharField(max_length=30, blank=True, default='', null=False)
    pincode = models.CharField(max_length=6, blank=True, default='', null=False)
    cart = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.user.username
    
    # Default Profile
    def create_profile(sender, instance, created, **kwargs):
        if created:
            user_profile = Profile(user=instance)
            user_profile.save()

    # Automate profile
    post_save.connect(create_profile, sender=User)

class Tag(models.Model): # Tags
    class typeOfTag(models.TextChoices):
        color = "c", 'Colour'
        mood = "mo", 'Mood'
        material = "ma", 'Material'
        message = "me", 'Message'
        pattern = "pa", 'Pattern'
        style = "st", 'Style'
        gender = "g", 'Gender'
        age_group = "a", 'Age Group'
        fit = "f", 'Fit Type'
        features = "fe", 'Feature'
        price = "p", 'Price'

    name = models.CharField(verbose_name="Tag Name", max_length=50, unique=True)
    description = models.TextField(verbose_name="Description", blank=True, null=True)
    score = models.PositiveIntegerField(editable=False, default=1)
    synonyms = models.TextField(blank=True, null=True)
    type = models.CharField(verbose_name="Type of Tag", max_length=2, choices=typeOfTag.choices, blank=True, null=True)
    noOfProducts = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.name} - {self.get_type_display()}'

class Size(models.Model): # Sizes
    
    size = models.CharField(max_length=5)

    def __str__(self):
        return self.size

class Product(models.Model): # Products
    class statusOfProduct(models.TextChoices):
        underReview = 'u', 'Under Review'
        approved = 'a', 'Approved'
    class materialChoices(models.TextChoices):
        cotton = 'c', "cotton"
        wool = 'w', "wool"
        polyester = 'p', "polyester"
        mix1 = 'm', "20% Cotton, 80% Polyester"
    class careInstructionsChoices(models.TextChoices):
        a = 'a', "..."
        b = 'b', "..."
        c = 'c', "..."
        d = 'd', "..."

    # Product Information
    # # Basic Details:
    name = models.CharField(max_length=100)
    keyname = models.CharField(max_length=100, default="", unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.CharField(max_length=1000, default='', blank=True, null=True)
    tags = models.ManyToManyField(Tag, verbose_name="Tags")
    price = models.DecimalField(default=0, max_digits=7, decimal_places=2)
    # Sales Part
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0, max_digits=7, decimal_places=2)
    discount = models.SmallIntegerField(default=0, editable=False)
    
    availableStock = models.IntegerField(default=0)
    sizes = models.ManyToManyField(Size, blank=True)
    artist = models.ForeignKey(Artist, verbose_name="Artist", on_delete=models.CASCADE, default=1)
    status = models.CharField(max_length=1, choices=statusOfProduct.choices, default='u')

    # # Extra Info
    weight = models.DecimalField(max_digits=5, decimal_places=4, verbose_name="Weight (in kg)", default=0.0) # Always in KG
    dimensions = models.TextField(max_length=50, default="")
    material = models.CharField(max_length=1, choices=materialChoices.choices, default='c')
    careInstructions = models.CharField(max_length=1, choices=careInstructionsChoices.choices, default='a')
    warranty = models.TextField(max_length=50, default="")
    perks = models.TextField(max_length=100, default="")



    # Other Details
    maxQuantityPerOrder = models.PositiveSmallIntegerField(default=5)
    date = models.DateField(auto_now_add=True)
    score = models.PositiveSmallIntegerField(default=1)
    
    # Limited drop
    is_limited_drop = models.BooleanField(default=False)

    # Data points
    # loads = models.PositiveIntegerField(default=0)
    loads = models.PositiveBigIntegerField(default=1, verbose_name="Number of Times Loaded") # Number of times the product was loaded to the screen
    views = models.PositiveIntegerField(default=1, verbose_name="Number of views")
    searches = models.PositiveIntegerField(default=0, verbose_name="Number of searches")
    inCartAll = models.PositiveIntegerField(default=0, verbose_name="Number of Cart Additions")
    rating = models.DecimalField(max_digits=5, decimal_places=4, default=5, verbose_name="Rating")
    noOfRatings = models.PositiveIntegerField(verbose_name = "Number of Ratings", default=1)
    noOfOrders = models.PositiveIntegerField(verbose_name="Number of Orders", default=0)
    noOfReturns = models.PositiveIntegerField(verbose_name="Number of Returns", default=0)
    noOfCancels = models.PositiveIntegerField(verbose_name="Number of Cancellations", default=0)

    def __str__(self):
        return str(self.name)
    
    def save(self, *args, **kwargs):
        if User.is_staff:
            if self.is_sale:
                self.discount = int(100*(1-self.sale_price/self.price))
            else:
                self.discount = 0
        super().save(*args, **kwargs)
    
    def updateLoadCount(self):
        with transaction.atomic():
            product = Product.objects.select_for_update().get(id=self.id)
            product.loads += 1
            product.save()
        product.refresh_from_db()

    def updateViewsCount(product):
        product.views += 1
        product.save()

    def updateSearchCount(product):
        product.searches += 1
        product.save()

    def updateProductCartCount(self):
        with transaction.atomic():
            product = Product.objects.select_for_update().get(id=self.id)
            product.inCartAll += 1
            product.save()
        product.refresh_from_db()

class Reviews(models.Model):
    username = models.ForeignKey(Profile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(blank=True, null=True)
    created_date = models.DateField(auto_now_add=True)
    updated_date = models.DateField(auto_now=True)
    up_votes = models.PositiveIntegerField(default=0)
    down_votes = models.PositiveIntegerField(default=0)
    response = models.TextField(blank=True, null=True)
    
    class Meta:
        constraints  = [
            models.UniqueConstraint(fields=['username', 'product'], name="Review")
        ]

class ProductImages(models.Model): # Images for Products
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    index = models.SmallIntegerField(default=0)
    image = models.ImageField(upload_to='uploads/images/')

    class Meta:
        verbose_name_plural = 'Product Images'
        ordering = ['product', 'index']
        constraints  = [
            models.UniqueConstraint(fields=['product', 'index'], name='Unique Image')
        ]

    def __str__(self):
        return f"({self.product.id}) {self.product.name} > Image {self.index}"
            
class DiscountsAndOffers(models.Model):
    products = models.ManyToManyField(Product)
    discountPercentage = models.DecimalField(name="Discount (in %)", max_digits=4, decimal_places=2)

class SearchQueries(models.Model):
    query = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    date = models.DateTimeField(auto_now=True, auto_now_add=False)
    
    def __str__(self):
        return str(self.id)

class User(AbstractUser):
    # Add custom fields for your user if any
    
    # Override the groups and user_permissions fields
    groups = models.ManyToManyField(
        Group,
        related_name='store_user_set',  # Add a unique related_name
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='store_user_permissions_set',  # Add a unique related_name
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )