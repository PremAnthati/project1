"""Django ORM examples for fetching orders and their customers."""


def before_optimization(Order):
    orders = Order.objects.all()[:50]
    return [(order.id, order.customer.name) for order in orders]


def after_optimization(Order):
    orders = Order.objects.select_related("customer")[:50]
    return [(order.id, order.customer.name) for order in orders]
