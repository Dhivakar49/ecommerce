class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if 'cart' not in self.session:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, product_id, quantity=1):
        product_id = str(product_id)
        if product_id in self.cart:
            self.cart[product_id] += quantity
        else:
            self.cart[product_id] = quantity
        self.session.modified = True

    def remove(self, product_id):
        product_id = str(product_id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.session.modified = True

    def clear(self):
        self.session['cart'] = {}
        self.session.modified = True

    def items(self):
        return self.cart
    def update(self, product_id, quantity):
       product_id = str(product_id)
       if quantity <= 0:
        # If user sets 0 or less, remove item
         self.remove(product_id)
       else:
          self.cart[product_id] = quantity
       self.session.modified = True

