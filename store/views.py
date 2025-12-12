from django.shortcuts import render

# Create your views here.
# store/views.py

from django.core.paginator import Paginator
from django.shortcuts import render
# from .models import CustomerProfile, Category, Product, ProductImage, Cart
# from .admin_views import manage_users, add_customer_profile, edit_customer_profile, delete_customer

# def home(request):
#     return render(request, 'store/home.html')
from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Product

from django.shortcuts import render, get_object_or_404,redirect
from .models import Product

def home(request):
    return render(request, 'store/index.html')

def home_view(request):
    featured_products = Product.objects.filter(is_active=True).order_by('-created_at')[:3]
    categories = Category.objects.all()[:5]

    wishlist_product_ids = []
    cart_product_ids = []

    if request.user.is_authenticated:
        # جلب المنتجات في المفضلة
        wishlist_product_ids = list(
            Wishlist.objects.filter(customer__user=request.user).values_list('product_id', flat=True)
        )

        # جلب المنتجات في السلة
        customer, _ = Customer.objects.get_or_create(user=request.user)
        cart_product_ids = list(
            CartItem.objects.filter(customer=customer).values_list('product_id', flat=True)
        )

    return render(request, 'store/index.html', {
        'featured_products': featured_products,
        'categories': categories,
        'wishlist_product_ids': wishlist_product_ids,
        'cart_product_ids': cart_product_ids
    })
from django.shortcuts import get_object_or_404
from .models import Product, Category,Review

def shop_view(request):
    category_id = request.GET.get('category')
    category = None

    if category_id:
        category = get_object_or_404(Category, id=category_id)
        product_list = Product.objects.filter(is_active=True, category=category).order_by('-created_at')
    else:
        product_list = Product.objects.filter(is_active=True).order_by('-created_at')
    # فلتر السعر
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        product_list = product_list.filter(price__gte=min_price)
    if max_price:
        product_list = product_list.filter(price__lte=max_price)

    paginator = Paginator(product_list, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    wishlist_product_ids = []
    cart_product_ids = []

    if request.user.is_authenticated:
        try:
            customer = Customer.objects.get(user=request.user)
            wishlist_product_ids = customer.wishlist.values_list('product_id', flat=True)
            cart_product_ids = customer.cart_items.values_list('product_id', flat=True)
        except Customer.DoesNotExist:
            pass

    categories = Category.objects.all()

    return render(request, 'store/shop.html', {
        'page_obj': page_obj,
        'wishlist_product_ids': wishlist_product_ids,
        'cart_product_ids': cart_product_ids,
        'categories': categories,
        'current_category': category,  # لعرض اسم التصنيف
    })




def product_detail_view(request, product_id):
    product = get_object_or_404(Product.objects.prefetch_related('images', 'reviews'), id=product_id, is_active=True)
    similar_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    reviews = product.reviews.all().order_by('-created_at')
    if request.method == 'POST' and request.user.is_authenticated:
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        customer = request.user.customer
        Review.objects.create(product=product, customer=customer, rating=rating, comment=comment)
        return redirect('product_detail', product_id=product.id)

    return render(request, 'store/product_detail.html', {
        'product': product,

        'similar_products': similar_products,
        'reviews': reviews
    })

from django.contrib.auth.decorators import login_required
from .models import Product, Wishlist, Customer

@login_required(login_url='login')
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    customer, created = Customer.objects.get_or_create(user=request.user)
    Wishlist.objects.get_or_create(customer=customer, product=product)
    return redirect(request.META.get('HTTP_REFERER', 'shop'))

@login_required(login_url='login')
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    customer, _ = Customer.objects.get_or_create(user=request.user)

    wishlist_item, created = Wishlist.objects.get_or_create(customer=customer, product=product)

    if not created:
        wishlist_item.delete()
        return JsonResponse({"status": "removed", "product_id": product_id})
    
    return JsonResponse({"status": "added", "product_id": product_id})



from .models import CartItem

@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    customer, _ = Customer.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(customer=customer, product=product)
    if created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect(request.META.get('HTTP_REFERER', 'shop'))

@login_required(login_url='login')
def remove_from_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    customer = get_object_or_404(Customer, user=request.user)

    CartItem.objects.filter(customer=customer, product=product).delete()

    return redirect(request.META.get('HTTP_REFERER', 'shop'))

@login_required(login_url='login')
def toggle_cart(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=product_id)
        customer, _ = Customer.objects.get_or_create(user=request.user)

        cart_item, created = CartItem.objects.get_or_create(customer=customer, product=product)
        print("poooooost")

        if not created:

            cart_item.delete()
            print(product_id,"nooooooot")
            return JsonResponse({"status": "removed", "product_id": product_id})
        else:
            cart_item.quantity = 1

            cart_item.save()
            print(product_id,"elssssssse")
            return JsonResponse({"status": "added", "product_id": product_id})

    return JsonResponse({"error": "Invalid request"}, status=400)


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from .models import Customer, CartItem

@login_required(login_url='login')
def cart_view(request):
    customer = get_object_or_404(Customer, user=request.user)
    cart_items = customer.cart_items.select_related('product').prefetch_related('product__images')

    subtotal = 0
    for item in cart_items:
        item.total = item.product.price * item.quantity
        subtotal += item.total

    total = subtotal  # يمكن لاحقاً إضافة خصومات أو ضرائب هنا

    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'total': total,
    })

# views.py
from django.http import JsonResponse
from django.views.decorators.http import require_POST

@require_POST
@login_required(login_url='login')
def ajax_increase_quantity(request, product_id):
    customer = get_object_or_404(Customer, user=request.user)
    item = get_object_or_404(CartItem, customer=customer, product_id=product_id)
    item.quantity += 1
    item.save()
    # total_price = item.product.price * item.quantity
    subtotal = sum(i.product.price * i.quantity for i in customer.cart_items.all())
    return JsonResponse({
            'quantity': item.quantity,
            'total': float(item.product.price * item.quantity),
            'subtotal': float(subtotal),
        })


@require_POST
@login_required(login_url='login')
def ajax_decrease_quantity(request, product_id):
    customer = get_object_or_404(Customer, user=request.user)
    item = get_object_or_404(CartItem, customer=customer, product_id=product_id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
        # total_price = item.product.price * item.quantity
        subtotal = sum(i.product.price * i.quantity for i in customer.cart_items.all())
        return JsonResponse({
            'quantity': item.quantity,
            'total': float(item.product.price * item.quantity),
            'subtotal': float(subtotal),
        })
    else:
        item.delete()
        return JsonResponse({'quantity': 0, 'deleted': True})
from django.views.decorators.http import require_POST

@require_POST
@login_required(login_url='login')
def ajax_remove_cart_item(request, product_id):
    customer = get_object_or_404(Customer, user=request.user)
    item = get_object_or_404(CartItem, customer=customer, product_id=product_id)
    item.delete()
    subtotal = sum(i.product.price * i.quantity for i in customer.cart_items.all())
    return JsonResponse({
        'deleted': True,
        'subtotal': float(subtotal),
    })

# store/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import CartItem

@login_required(login_url='login')
def checkout_view(request):
    customer = request.user.customer
    cart_items = CartItem.objects.filter(customer=customer)

    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    total = subtotal

    return render(request, 'store/checkout.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'total': total
    })

def thankyou(request):
    return render(request, 'store/thankyou.html')


from django.contrib.auth.models import User
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .models import Customer

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        phone = request.POST['phone']
        address = request.POST['address']

        user = User.objects.create_user(username=username, email=email, password=password)
        customer = Customer.objects.create(user=user, phone=phone, address=address)
        login(request, user)
        return redirect('home')  # غيّر الرابط حسب ما تريد
    return render(request, 'store/register.html')


from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('shop')
        else:
            return render(request, 'store/login.html', {'error': 'Invalid credentials'})
    return render(request, 'store/login.html')


from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')  # أو أي صفحة تريد

from .models import Category

def category_list_view(request):
    categories = Category.objects.all()  # جلب الفئات الرئيسية فقط
    return render(request, 'store/category_list.html', {'categories': categories})


def about(request):
    return render(request, 'store/about.html')

def showcart(request):
    return render(request, 'store/cart.html')

def contact(request):
    return render(request, 'store/contact.html')
def services(request):
    return render(request, 'store/services.html')

def admin_dashboard(request):
    return render(request, 'admin1/pages/dashboard.html')







