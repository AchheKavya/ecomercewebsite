from django.urls import path
from .views import CategoryListView, ProductListView,ProductDetailView

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='categories'),
    path('products/<int:category_id>/', ProductListView.as_view(), name='products'),
    path('product/<int:product_id>/', ProductDetailView.as_view(), name='product_detail'),
    

]
