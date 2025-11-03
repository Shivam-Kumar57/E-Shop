from django.shortcuts import render
from django.views import View
from store.models.customer import Customer
from store.models.orders import Order

class OrderView(View):
    def get(self, request):
        customer_id = request.session.get('customer')
        customer = Customer(id=customer_id)
        orders = Order.get_orders_by_customer(customer)
        return render(request, 'orders.html', {'orders': orders})
