from django.urls import path
from .views import checkout_view, order_success,my_orders

urlpatterns = [
    path("checkout/", checkout_view, name="checkout"),
    path("success/", order_success, name="order_success"),
    path("my-orders/", my_orders, name="my_orders"),
]
