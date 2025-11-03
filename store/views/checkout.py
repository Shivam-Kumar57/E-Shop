from django.shortcuts import redirect
from django.views import View
from store.models.product import Product
from store.models.customer import Customer
from store.models.orders import Order


class CheckOut(View):
    def post(self, request):
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        customer_id = request.session.get('customer')
        cart = request.session.get('cart')

        # agar cart empty ho to redirect
        if not cart:
            return redirect('cart')

        products = Product.get_products_by_id(list(cart.keys()))
        print(address, phone, customer_id, cart)

        for product in products:
            order = Order(
                customer=Customer(id=customer_id),
                product=product,
                price=product.price,
                address=address,
                phone=phone,
                quantity=cart.get(str(product.id))
            )
            order.placeOrder()   # ✅ custom save method use kiya hai

        # order ke baad cart empty kar dena
        request.session['cart'] = {}

        return redirect('orders')  # ✅ ab user ko 'orders' page pe le jao
