from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, CartItem

DB_NAME = 'shop_db'


def get_or_create_cart(request):
    """Get or create a cart based on session"""
    if not request.session.session_key:
        request.session.create()
    
    session_key = request.session.session_key
    cart, created = Cart.objects.using(DB_NAME).get_or_create(session_key=session_key)
    return cart


@login_required
def product_list(request):
    """Display all products"""
    products = Product.objects.using(DB_NAME).all()
    cart = get_or_create_cart(request)
    cart_count = cart.get_total_items()
    
    # Filter by category if provided
    category = request.GET.get('category')
    if category:
        products = products.filter(category=category)
    
    # Search functionality
    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)
    
    categories = Product.objects.using(DB_NAME).values_list('category', flat=True).distinct()
    
    return render(request, 'shop/product_list.html', {
        'products': products,
        'categories': categories,
        'cart_count': cart_count,
        'current_category': category,
    })


@login_required
def product_detail(request, pk):
    """Display single product details"""
    product = get_object_or_404(Product.objects.using(DB_NAME), pk=pk)
    cart = get_or_create_cart(request)
    cart_count = cart.get_total_items()
    
    return render(request, 'shop/product_detail.html', {
        'product': product,
        'cart_count': cart_count,
    })


@login_required
def add_to_cart(request, product_id):
    """Add a product to cart"""
    product = get_object_or_404(Product.objects.using(DB_NAME), pk=product_id)
    cart = get_or_create_cart(request)
    
    # Check if item already in cart
    cart_item, created = CartItem.objects.using(DB_NAME).get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save(using=DB_NAME)
    
    # If AJAX request, return JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.get_total_items(),
            'message': f'{product.name} added to cart!'
        })
    
    return redirect('product_list')


@login_required
def cart_view(request):
    """Display cart contents"""
    cart = get_or_create_cart(request)
    cart_items = CartItem.objects.using(DB_NAME).filter(cart=cart).select_related('product')
    
    return render(request, 'shop/cart.html', {
        'cart': cart,
        'cart_items': cart_items,
        'cart_count': cart.get_total_items(),
    })


@login_required
def update_cart(request, item_id):
    """Update cart item quantity"""
    cart_item = get_object_or_404(CartItem.objects.using(DB_NAME), pk=item_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save(using=DB_NAME)
        else:
            cart_item.delete(using=DB_NAME)
    
    return redirect('cart_view')


@login_required
def remove_from_cart(request, item_id):
    """Remove item from cart"""
    cart_item = get_object_or_404(CartItem.objects.using(DB_NAME), pk=item_id)
    cart_item.delete(using=DB_NAME)
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        cart = get_or_create_cart(request)
        return JsonResponse({
            'success': True,
            'cart_count': cart.get_total_items(),
            'cart_total': float(cart.get_total()),
        })
    
    return redirect('cart_view')
