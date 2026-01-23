
from django.views import View
from django.shortcuts import render
from .models import Category, Product
from django.shortcuts import render, get_object_or_404,redirect
from django.core.paginator import Paginator
class CategoryListView(View):
    def get(self, request):
        categories = Category.objects.all()
        return render(request, 'categories.html', {'categories': categories})



class ProductListView(View):
    def get(self, request, category_id):
<<<<<<< HEAD
        products = Product.objects.filter(category_id=category_id)
        paginator=Paginator(products,6)
        page_number=request.GET.get('page')
        page_obj=paginator.get_page(page_number)
        return render(request, 'products.html', {'products': products,'page_obj':page_obj})
=======
        category = get_object_or_404(Category, id=category_id)
        products = Product.objects.filter(category=category)

        return render(request, 'products.html', {
            'products': products,
            'category': category
        })

>>>>>>> 51094d575e4ebcbe18fe4cf843d12b52041381f0



class ProductDetailView(View):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        return render(request, 'product detail.html', {'product': product})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')



def cart_view(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        product.qty = qty
        product.subtotal = product.price * qty
        total += product.subtotal
        products.append(product)

    return render(request, 'cart.html', {
        'products': products,
        'total': total
    })


<<<<<<< HEAD
# def product_list(request):
#     product=Product.objects.all()
#     paginator=Paginator(product,4)
#     page_number=request.GET.get('page')
#     page_obj=paginator.get_page(page_number)

#     return render(request,'products.html',{'page_obj':page_obj})
=======
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart

    return redirect('cart')
>>>>>>> 51094d575e4ebcbe18fe4cf843d12b52041381f0
