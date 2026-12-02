from django.shortcuts import render
from .models import Product
from django.http import HttpResponse

# Create your views here.
def products_list(request):
    products = Product.objects.all().order_by("created_at")
    return render(request, 'products/products_list.html', {"products":products})

def product_page(request, slug):
    return HttpResponse(slug)