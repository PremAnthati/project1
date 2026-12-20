# Sliding-Window Rate Limiter

The `allow(user_id, now_ts)` method allows up to five accepted requests in a rolling 60-second window for each user.

## Data structure and boundary

A dictionary maps user IDs to deques of timestamps. Before processing a request, pop all timestamps less than or equal to `now_ts - 60`. At exactly 60 seconds a timestamp expires. If five timestamps remain, reject the request. Otherwise append the timestamp and allow it.

Each accepted timestamp is appended and removed at most once, giving amortized O(1) time per request. Each user stores at most five timestamps, giving O(U) space for U distinct users.

## Tests

Run with Python 3 (no third-party dependencies):

```bash
cd rate_limiter
python -m unittest -v
```

Tests cover the first five requests, the sixth request, exact 60-second boundary and independent users.

## Assumptions and limitations

Only accepted requests count toward the limit. Timestamps are provided in nondecreasing order per user. The demo is single-process, in-memory, and assumes calls are serialized. A multithreaded or distributed deployment needs synchronization or shared atomic storage. Inactive user entries are not proactively removed; a long-lived service should evict inactive users.
