
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    shop_name = "My Awesome Shop"
    featured_products = [
        {"id": 1, "name": "Laptop", "price": 1200},
        {"id": 2, "name": "Smartphone", "price": 800},
    ]
    return render(request, "shop_home.html", {
        "shop_name": shop_name,
        "featured_products": featured_products
    })

def product(request):
    product = {"id": 1, "name": "Laptop", "price": 1200, "description": "A high-end laptop for professionals."}
    return render(request, "shop_product.html", {"product": product})

# New: Product list view
def product_list(request):
    products = [
        {"id": 1, "name": "Laptop", "price": 1200},
        {"id": 2, "name": "Smartphone", "price": 800},
        {"id": 3, "name": "Headphones", "price": 150},
    ]
    return render(request, "shop_product_list.html", {"products": products})

# New: Product detail view
def product_detail(request, product_id):
    products = {
        1: {"id": 1, "name": "Laptop", "price": 1200, "description": "A high-end laptop for professionals."},
        2: {"id": 2, "name": "Smartphone", "price": 800, "description": "A powerful smartphone with a great camera."},
        3: {"id": 3, "name": "Headphones", "price": 150, "description": "Noise-cancelling over-ear headphones."},
    }
    product = products.get(product_id)
    return render(request, "shop_product_detail.html", {"product": product})
