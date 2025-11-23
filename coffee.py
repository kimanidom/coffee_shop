class Coffee:
    all_coffees = []
    
    def __init__(self, name):
        self._name = None
        self.name = name
        Coffee.all_coffees.append(self)
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Name must be a string")
        if len(value) < 3:
            raise ValueError("Name must be at least 3 characters long")
        if hasattr(self, '_name') and self._name is not None:
            raise AttributeError("Coffee name cannot be changed after instantiation")
        self._name = value
    
    def orders(self):
        from order import Order
        return [order for order in Order.all_orders if order.coffee == self]
    
    def customers(self):
        return list({order.customer for order in self.orders()})
    
    def num_orders(self):
        return len(self.orders())
    
    def average_price(self):
        orders = self.orders()
        if not orders:
            return 0
        total_price = sum(order.price for order in orders)
        return total_price / len(orders)