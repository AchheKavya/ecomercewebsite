



from django.views import View
from .models import Category, Product
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator

class CategoryListView(View):
    def get(self, request):
        categories = Category.objects.all()
        return render(request, 'categories.html', {'categories': categories})


class ProductListView(View):
    def get(self, request, category_id):
        category = get_object_or_404(Category, id=category_id)
        products = Product.objects.filter(category=category)

        paginator = Paginator(products, 6)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, 'products.html', {
            'category': category,
            'page_obj': page_obj,
        })


class ProductDetailView(View):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        return render(request, 'product detail.html', {'product': product})



def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    cart[pid] = cart.get(pid, 0) + 1
    request.session['cart'] = cart
    request.session.modified = True

    return redirect("cart")


def cart_view(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for pid, qty in cart.items():
        product = get_object_or_404(Product, id=pid)
        product.qty = qty
        product.subtotal = product.price * qty
        total += product.subtotal
        products.append(product)

    return render(request, 'cart.html', {
        'products': products,
        'total': total
    })


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        del cart[pid]
        request.session['cart'] = cart
        request.session.modified = True

    return redirect('cart')


def increase_qty(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    cart[pid] = cart.get(pid, 0) + 1
    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def decrease_qty(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        if cart[pid] > 1:
            cart[pid] -= 1
        else:
            del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')
