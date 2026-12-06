from django.shortcuts import render
from .models import Order

def home(request):

    orders = Order.objects.all()

    return render(request, 'home.html', {'orders': orders})