import pytest
from customer import Customer
from coffee import Coffee
from order import Order

class TestOrder:
    def test_order_creation(self):
        customer = Customer("John")
        coffee = Coffee("Espresso")
        order = Order(customer, coffee, 5.0)
        
        assert order.customer == customer
        assert order.coffee == coffee
        assert order.price == 5.0
    
    def test_invalid_price(self):
        customer = Customer("Jane")
        coffee = Coffee("Latte")
        
        with pytest.raises(ValueError):
            Order(customer, coffee, 0.5)
        with pytest.raises(ValueError):
            Order(customer, coffee, 15.0)
    
    def test_order_relationships(self):
        customer = Customer("Bob")
        coffee = Coffee("Cappuccino")
        order = Order(customer, coffee, 6.5)
        
        assert order in customer.orders()
        assert order in coffee.orders()