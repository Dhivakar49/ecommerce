from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,Category,Order,OrderItem
from .cart import Cart
from django.views.decorators.http import require_POST

def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, "catalog/product_list.html", {
        'products': products,
        'categories': categories
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "catalog/product_detail.html", {'product': product})

def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()
    return render(request, "catalog/product_list.html", {
        'products': products,
        'current_category': category
    })

def add_to_cart(request, product_id):
    cart = Cart(request)
    cart.add(product_id)
    return redirect('cart_view')
def cart_view(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = []
    total = 0

    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, "catalog/cart.html", {
        'cart_items': cart_items,
        'total': total
    })
def remove_from_cart(request, product_id):
    cart = Cart(request)
    cart.remove(product_id)
    return redirect('cart_view')

def update_cart(request, product_id):
    quantity = int(request.GET.get('qty', 1))
    cart = Cart(request)
    cart.update(product_id, quantity)
    return redirect('cart_view')

def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart_view')

    # Calculate cart items for display
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = []
    total = 0
    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        city = request.POST.get('city')
        postal_code = request.POST.get('postal_code')

        order = Order.objects.create(name=name, phone=phone, address=address)

        for product in products:
            quantity = cart[str(product.id)]
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

        # Clear cart after order
        Cart(request).clear()

        return render(request, "catalog/checkout_success.html", {
            'order': order,
            'total': total
        })

    return render(request, "catalog/checkout.html", {
        'cart_items': cart_items,
        'total': total
    })