from django.shortcuts import render
from .models import Category, MenuItem


def home(request):
    categories = Category.objects.all()
    products = MenuItem.objects.filter(available=True)

    context = {
        'categories': categories,
        'products': products,
    }

    return render(request, 'menu/home.html', context)
def product_detail(request, product_id):
    product = MenuItem.objects.get(id=product_id)

    context = {
        'product': product
    }

    return render(request, 'menu/product_detail.html', context)