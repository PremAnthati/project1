import unittest

from rate_limiter import RateLimiter


class RateLimiterTests(unittest.TestCase):
    def setUp(self):
        self.rl = RateLimiter()

    def test_first_five_requests_allowed(self):
        for t in range(5):
            self.assertTrue(self.rl.allow("user1", t))

    def test_sixth_request_rejected(self):
        for t in range(5):
            self.rl.allow("user1", t)
        self.assertFalse(self.rl.allow("user1", 5))

    def test_exactly_sixty_seconds(self):
        for t in range(5):
            self.rl.allow("user1", t)
        self.assertFalse(self.rl.allow("user1", 59.999))
        self.assertTrue(self.rl.allow("user1", 60))
        self.assertFalse(self.rl.allow("user1", 60))

    def test_independent_users(self):
        for t in range(5):
            self.rl.allow("user1", t)
        self.assertFalse(self.rl.allow("user1", 5))
        self.assertTrue(self.rl.allow("user2", 5))


if __name__ == "__main__":
    unittest.main()
