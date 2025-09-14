from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from crud_app.models import Book
from django.urls import reverse
from userapp.models import Cart, CartItem
from django.contrib.auth.decorators import login_required
import stripe

def user_home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'userapp/home.html')

def user_books(request):
    books = Book.objects.all()
    paginator = Paginator(books, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'userapp/book_list.html', {'page_obj': page_obj})

def user_book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'userapp/book_detail.html', {'book': book})

def user_search(request):
    query = request.GET.get('q')
    books = Book.objects.filter(Q(title__icontains=query)) if query else []
    return render(request, 'userapp/search.html', {'books': books, 'query': query})

@login_required
def add_to_cart(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.quantity > 0:
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_item, item_created = CartItem.objects.get_or_create(cart=cart, book=book)
        if not item_created and cart_item.quantity < book.quantity:
            cart_item.quantity += 1
            cart_item.save()
    return redirect('view_cart')

@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.cartitem_set.all()
    total_price = sum(item.book.price * item.quantity for item in cart_items)
    total_items = sum(item.quantity for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'total_items': total_items,
    }
    return render(request, 'userapp/cart.html', context)

@login_required
def increase_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    if cart_item.quantity < cart_item.book.quantity:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('view_cart')

@login_required
def decrease_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    return redirect('view_cart')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    return redirect('view_cart')

@login_required
def create_checkout_session(request):
    cart_items = CartItem.objects.filter(cart__user=request.user)

    if request.method == 'POST' and cart_items.exists():
        stripe.api_key = settings.STRIPE_SECRET_KEY

        line_items = []
        for item in cart_items:
            line_items.append({
                'price_data': {
                    'currency': 'INR',
                    'unit_amount': int(item.book.price * 100),
                    'product_data': {'name': item.book.title},
                },
                'quantity': item.quantity
            })

        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=line_items,
            mode='payment',
            success_url=request.build_absolute_uri(reverse('success')),
            cancel_url=request.build_absolute_uri(reverse('cancel')),
        )
        return redirect(checkout_session.url, code=303)

    return redirect('view_cart')

@login_required
def success(request):
    cart_items = CartItem.objects.filter(cart__user=request.user)

    for item in cart_items:
        product = item.book
        if product.quantity >= item.quantity:
            product.quantity -= item.quantity
            product.save()

    cart_items.delete()
    return render(request, 'userapp/success.html')

def cancel(request):
    return render(request, 'userapp/cancel.html')
