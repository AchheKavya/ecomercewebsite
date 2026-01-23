from django.urls import path
from .views import CategoryListView, ProductListView,ProductDetailView,add_to_cart,cart_view
from .views import remove_from_cart
urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='categories'),
    path('products/<int:category_id>/', ProductListView.as_view(), name='products'),
    path('product/<int:product_id>/', ProductDetailView.as_view(), name='product_detail'),
    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'), 
    path('cart/', cart_view, name='cart'),
<<<<<<< HEAD

=======
    path('remove-from-cart/<int:product_id>/', remove_from_cart, name='remove_from_cart'),
>>>>>>> 51094d575e4ebcbe18fe4cf843d12b52041381f0
]


