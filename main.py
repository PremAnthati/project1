"""Demonstration of a transactional, idempotent payment API."""
import os
import uuid

import psycopg
from fastapi import FastAPI, Header, HTTPException
from psycopg.types.json import Jsonb
from pydantic import BaseModel, Field

app = FastAPI(title="Idempotent Payment API")


class Payment(BaseModel):
    amount: int = Field(gt=0, le=2147483647)


@app.post("/payments", status_code=201)
def create_payment(
    payment: Payment,
    key: str = Header(..., alias="Idempotency-Key", min_length=1, max_length=255),
):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO payments (idempotency_key, amount)
                VALUES (%s, %s)
                ON CONFLICT (idempotency_key) DO NOTHING
                RETURNING idempotency_key
                """,
                (key, payment.amount),
            )

            if cur.fetchone() is None:
                cur.execute(
                    """
                    SELECT amount, response
                    FROM payments
                    WHERE idempotency_key = %s
                    """,
                    (key,),
                )
                amount, response = cur.fetchone()

                if amount != payment.amount:
                    raise HTTPException(
                        status_code=409,
                        detail="Key reused with different amount",
                    )

                return response

            # Simulated payment: no external gateway is called.
            response = {
                "payment_id": str(uuid.uuid4()),
                "amount": payment.amount,
                "status": "success",
            }

            cur.execute(
                """
                UPDATE payments SET response = %s
                WHERE idempotency_key = %s
                """,
                (Jsonb(response), key),
            )

            return response
