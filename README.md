# Idempotent Payment API

A **simulated** payment endpoint built with FastAPI and PostgreSQL to demonstrate idempotency and concurrent request handling. It does not charge real money.

## Setup

Create a PostgreSQL database and set its connection URL through the `DATABASE_URL` environment variable.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL='postgresql://USER:PASSWORD@localhost:5432/payments'
psql "$DATABASE_URL" -f schema.sql
uvicorn main:app --reload
```

Interactive documentation: http://localhost:8000/docs

## Example

```bash
curl -i -X POST http://localhost:8000/payments \
  -H 'Content-Type: application/json' \
  -H 'Idempotency-Key: demo-payment-001' \
  -d '{"amount": 500}'
```

Repeat the same request with the same key and amount to receive the same stored response, including the original payment ID and HTTP 201 status. Reusing that key with a different amount returns HTTP 409. Amounts are positive integer minor units.

## Concurrent requests

The primary key on `idempotency_key` enforces uniqueness. Under PostgreSQL's default READ COMMITTED isolation, concurrent inserts for the same key are synchronized by the unique index. The winning transaction creates and stores the response; the losing transaction waits and then reads the committed response in a separate statement. If the winner rolls back, another request can claim the key. All database changes are committed together.

## Production limitations

This demonstration does not integrate a payment provider, authenticate users, or perform a real charge. In a real system, scope keys to authenticated customers, retain a request fingerprint and response status, and pass the idempotency key to the payment provider. Database atomicity alone cannot prevent a repeated external charge after a crash; provider idempotency and reconciliation are required.
