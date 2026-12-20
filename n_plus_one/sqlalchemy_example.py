"""SQLAlchemy examples for a many-to-one Order.customer relationship."""
from sqlalchemy.orm import joinedload, selectinload


def before_optimization(session, Order):
    orders = session.query(Order).limit(50).all()
    return [(order.id, order.customer.name) for order in orders]


def after_optimization(session, Order):
    orders = (
        session.query(Order)
        .options(joinedload(Order.customer))
        .limit(50)
        .all()
    )
    return [(order.id, order.customer.name) for order in orders]


def batch_optimization(session, Order):
    orders = (
        session.query(Order)
        .options(selectinload(Order.customer))
        .limit(50)
        .all()
    )
    return [(order.id, order.customer.name) for order in orders]
