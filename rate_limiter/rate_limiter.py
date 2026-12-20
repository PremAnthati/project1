"""In-memory sliding-window rate limiter (five requests per 60 seconds)."""
from collections import defaultdict, deque


class RateLimiter:
    def __init__(self):
        self.requests = defaultdict(deque)

    def allow(self, user_id, now_ts):
        q = self.requests[user_id]

        while q and q[0] <= now_ts - 60:
            q.popleft()

        if len(q) >= 5:
            return False

        q.append(now_ts)
        return True
