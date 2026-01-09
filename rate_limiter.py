import redis

class RateLimiter:
    def __init__(self):
        self.redis = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )

    def allow_request(self, ip_address, api_route, max_requests, window_seconds):
        key = f"rate:{ip_address}:{api_route}"
        count = self.redis.incr(key)

        if count == 1:
            self.redis.expire(key, window_seconds)

        return count <= max_requests
