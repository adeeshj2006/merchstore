from django.urls import path
from . import views
urlpatterns = [
    path('track-order', views.trackOrdersAll, name="trackOrdersAll"),
]
