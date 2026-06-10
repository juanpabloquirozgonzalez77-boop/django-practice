from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
# Create your views here.
def index(request):
    context = {
        "current_date": datetime.now,
        "user": {
            'name': 'John Doe',
            'email': 'john@example.com'
        },
        "product_price": 199.9999,
        "random_text": 'Lorem ipsum dolor sit amet, consectetur  adispiscing elit.'
    }
    return render(request, "index.html", context)