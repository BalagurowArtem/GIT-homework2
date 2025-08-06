from django.shortcuts import render
from .models import Master, Service, Order

def landing(request):
    masters = Master.objects.all()
    services = Service.objects.all()
    return render(request, 'landing.html', {'masters': masters, 'services': services})

def thanks(request):
    return render(request, 'core/thanks.html')

def orders_list(request):
    orders = Order.objects.all()
    return render(request, 'core/orders_list.html', {'orders': orders})

def order_detail(request, order_id):
    order = Order.objects.get(id=order_id)
    return render(request, 'core/order_detail.html', {'order': order})