from django.urls import path
from . import views
urlpatterns = [
    path('payment_success', views.payment_success, name="payment_success"),
    path('checkout/confirm-order', views.confirmOrder, name="confirmOrder"),
    path('checkout/confirm-personal-details', views.confirmPersonalDetails, name="confirmPersonalDetails"),
    path('make-payment', views.makePayment, name="makePayment"),
    path('new-order', views.newOrder, name="newOrder"),
    path('track-order', views.trackOrder, name="trackOrder"),
]
