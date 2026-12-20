# Fixing the N+1 Query Problem

When listing 50 orders with customer names, lazy loading can issue one query to retrieve orders and up to 50 additional queries to retrieve customers. These extra database round trips increase latency.

## Django

```python
# Before: up to 51 queries
orders = Order.objects.all()[:50]
for order in orders:
    print(order.id, order.customer.name)

# After: one query
orders = Order.objects.select_related("customer")[:50]
for order in orders:
    print(order.id, order.customer.name)
```

## SQLAlchemy

```python
from sqlalchemy.orm import joinedload, selectinload

# JOIN-based eager loading: one query
orders = session.query(Order).options(
    joinedload(Order.customer)
).limit(50).all()

# IN-based eager loading: two queries for up to 50 orders
orders = session.query(Order).options(
    selectinload(Order.customer)
).limit(50).all()

for order in orders:
    print(order.id, order.customer.name)
```

| Strategy | Maximum SELECT statements for 50 orders |
| --- | ---: |
| Lazy loading | 51 |
| JOIN-based eager loading | 1 |
| IN-based eager loading | 2 |

For a many-to-one relationship such as Order.customer, a JOIN is generally an appropriate eager-loading strategy. An IN query is also useful, particularly for loading collections without multiplying parent rows.

These examples assume existing ORM models, a configured database, and (for SQLAlchemy) an active session. Actual lazy query counts can be lower when customers repeat and relationships are already cached.
