#!/usr/bin/env python3

from customer import Customer
from coffee import Coffee
from order import Order

def main():
    # Create customers
    customer1 = Customer("Alice")
    customer2 = Customer("Bob")
    customer3 = Customer("Charlie")
    
    # Create coffees
    coffee1 = Coffee("Espresso")
    coffee2 = Coffee("Latte")
    coffee3 = Coffee("Cappuccino")
    
    # Create orders
    order1 = Order(customer1, coffee1, 5.0)
    order2 = Order(customer1, coffee2, 6.5)
    order3 = Order(customer2, coffee1, 4.5)
    order4 = Order(customer2, coffee3, 7.0)
    order5 = Order(customer3, coffee1, 5.5)
    order6 = Order(customer3, coffee1, 6.0)
    
    # Test relationships
    print(f"{customer1.name}'s orders: {[order.coffee.name for order in customer1.orders()]}")
    print(f"{customer1.name}'s coffees: {[coffee.name for coffee in customer1.coffees()]}")
    
    print(f"{coffee1.name} orders: {coffee1.num_orders()}")
    print(f"{coffee1.name} average price: ${coffee1.average_price():.2f}")
    
    # Test most_aficionado
    top_customer = Customer.most_aficionado(coffee1)
    if top_customer:
        print(f"Biggest spender on {coffee1.name}: {top_customer.name}")
    
    # Test validations
    try:
        invalid_customer = Customer("ThisNameIsWayTooLongForValidation")
    except ValueError as e:
        print(f"Validation works: {e}")
    
    try:
        invalid_coffee = Coffee("A")
    except ValueError as e:
        print(f"Validation works: {e}")
    
    try:
        invalid_order = Order(customer1, coffee1, 15.0)
    except ValueError as e:
        print(f"Validation works: {e}")

if __name__ == '__main__':
    main()
    import ipdb; ipdb.set_trace()