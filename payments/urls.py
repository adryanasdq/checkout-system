from django.urls import path
from .views import create_transaction, payment_notification


urlpatterns = [
    path("checkout/", create_transaction),
    path("notification/", payment_notification),
]

