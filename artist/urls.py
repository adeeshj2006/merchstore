from django.urls import path
from . import views
urlpatterns = [
    path('register/', views.registerArtist, name="registerArtist"),
    path('add-social-media/', views.artistInfo, name="artistInfo"),
    path('adminpanel', views.artistAdminPanel, name="artistAdminPanel"),
    path('addProduct/', views.addProduct, name="addProduct"),
    path('home/', views.artistHome, name="artistHome")
]
