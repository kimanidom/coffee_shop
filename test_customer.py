import pytest
from customer import Customer
from coffee import Coffee
from order import Order

class TestCustomer:
    def test_customer_creation(self):
        customer = Customer("John")
        assert customer.name == "John"
    
    def test_invalid_name_length(self):
        with pytest.raises(ValueError):
            Customer("")
        with pytest.raises(ValueError):
            Customer("ThisNameIsWayTooLong")
    
    def test_customer_orders(self):
        customer = Customer("Jane")
        coffee = Coffee("Latte")
        order = Order(customer, coffee, 5.0)
        
        assert order in customer.orders()
        assert len(customer.orders()) == 1
    
    def test_customer_coffees(self):
        customer = Customer("Bob")
        coffee1 = Coffee("Espresso")
        coffee2 = Coffee("Cappuccino")
        Order(customer, coffee1, 4.5)
        Order(customer, coffee2, 6.0)
        
        assert len(customer.coffees()) == 2
        assert coffee1 in customer.coffees()
        assert coffee2 in customer.coffees()