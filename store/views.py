
from django.views import View
from django.shortcuts import render
from .models import Category, Product
from django.shortcuts import render, get_object_or_404
from .models import Product

class CategoryListView(View):
    def get(self, request):
        categories = Category.objects.all()
        return render(request, 'categories.html', {'categories': categories})


class ProductListView(View):
    def get(self, request, category_id):
        products = Product.objects.filter(category_id=category_id)
        return render(request, 'products.html', {'products': products})



class ProductDetailView(View):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        return render(request, 'product detail.html', {'product': product})
