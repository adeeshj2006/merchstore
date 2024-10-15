from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('discover/', views.discover, name='discover'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('register/', views.register_user, name='register'),
    path('addProductImage/', views.addProductImage, name="addProductImage"),
    # path('register_influencer/', views.register_influencer, name='register_influencer'),
    path('update_password/', views.update_password, name='update_password'),
    path('update_info/', views.update_info, name="update_info"),
    path('update_profile/', views.update_profile, name='update_profile'),
    path('product/<str:keyname>', views.product, name='product'),
    path('category/<str:keyname>', views.category, name='category'),
    path('category_summary/', views.category_summary, name='category_summary'),
    path('notyet/', views.notYet, name="notYet"),
]
