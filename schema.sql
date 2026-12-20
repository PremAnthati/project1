CREATE TABLE IF NOT EXISTS payments (
    idempotency_key VARCHAR(255) PRIMARY KEY,
    amount INTEGER NOT NULL CHECK (amount > 0),
    response JSONB
);
