from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from store.models import Product
from .models import Order, OrderItem

@login_required
def checkout_view(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart')

    products = []
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        product.qty = qty
        product.subtotal = product.price * qty
        total += product.subtotal
        products.append(product)

    if request.method == "POST":
        full_name = request.POST.get("full_name")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        order = Order.objects.create(
            user=request.user,
            full_name=full_name,
            phone=phone,
            address=address,
            total_amount=total
        )

        for product in products:
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=product.qty,
                price=product.price
            )

        request.session['cart'] = {}   # ✅ clear cart
        return redirect('order_success')

    return render(request, "checkout.html", {
        "products": products,
        "total": total
    })


@login_required
def order_success(request):
    return render(request, "order_success.html")
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Order

# @login_required
# def my_orders(request):
#     orders = Order.objects.filter(user=request.user).order_by('-created_at')
#     return render(request, "my_orders.html", {"orders": orders})
   

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).prefetch_related("items__product").order_by("-created_at")
    return render(request, "my_orders.html", {"orders": orders})