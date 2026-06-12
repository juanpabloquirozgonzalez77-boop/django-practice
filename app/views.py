from django.shortcuts import render

# Create your views here.
def index(request):
    products = [
        {'name': 'Laptop','price':  999.99},
        {'name': 'Smartphone', 'price': 499.99},
        {'name': 'Headphones','price': 99.99},
        {'name': 'Camera', 'price': 799.99}
    ]
    # my_products_set = set()
    # my_products_set.add(frozenset(products))
    context = {
       "products": products
    }       
    return render(request, "index.html", context)