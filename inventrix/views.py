from django.shortcuts import render, redirect
from django.db.models import Sum, F
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Product
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout 


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


@login_required
def dashboard_view(request):
    total_products = Product.objects.count()

    total_stock = Product.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    inventory_value = Product.objects.aggregate(
        total=Sum(F('quantity') * F('price'))
    )['total'] or 0

    low_stock = Product.objects.filter(quantity__lt=5).count()

    context = {
        'total_products': total_products,
        'total_stock': total_stock,
        'inventory_value': inventory_value,
        'low_stock': low_stock,
    }

    return render(request, 'dashboard.html', context)


@login_required
def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {
        'products': products
    })


@login_required
def product_add_view(request):
    return render(request, 'products/product_add.html')

@login_required
def profile_view(request):
    user = request.user

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()
        return redirect('profile')

    return render(request, 'profile.html')

def about_view(request):
    return render(request, 'about.html')

def logout_view(request):
    logout(request)
    return redirect('login')


