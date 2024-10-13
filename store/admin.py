from django.contrib import admin
from .models import Category, Customer, Product, Order, Profile, Artist, ProductImages, Size, Tag
from django.contrib.auth.models import User

admin.site.register(Category)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(Profile)
admin.site.register(Artist)
admin.site.register(ProductImages)
admin.site.register(Size)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
	list_display = ('name', 'type_display','score')  # Add the custom display method here
	ordering = ['-score', ]

	def type_display(self, obj):
		return obj.get_type_display()  # Use get_type_display() to get the human-readable value
	
	type_display.short_description = 'Type'  # This is the header name in the admin list view



# Mix profile info and user info
class ProfileInline(admin.StackedInline):
	model = Profile

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ['name', 'price', 'rating', 'score']  # Customize the list view if necessary
	filter_horizontal = ['sizes', 'tags']  # Makes the ManyToManyField more user-friendly
	ordering = ["-score"]



# Extend User Model
class UserAdmin(admin.ModelAdmin):
	model = User
	field = ["username", "first_name", "last_name", "email"]
	inlines = [ProfileInline]


# Unregister the old way
admin.site.unregister(User)

# Re-Register the new way
admin.site.register(User, UserAdmin)