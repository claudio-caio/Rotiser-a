class Cart:

    def __init__(self, request):

        self.session = request.session

        cart = self.session.get("cart")

        if not cart:
            cart = self.session["cart"] = {}

        self.cart = cart


    def add(self, producto_id, cantidad=1):

        producto_id = str(producto_id)

        if producto_id in self.cart:

            self.cart[producto_id] += cantidad

        else:

            self.cart[producto_id] = cantidad

        self.session.modified = True


    def remove(self, producto_id):

        producto_id = str(producto_id)

        if producto_id in self.cart:

            del self.cart[producto_id]

            self.session.modified = True