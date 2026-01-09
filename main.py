import time
from rate_limiter import RateLimiter

rl = RateLimiter()

ip = "1.1.1.1"
route = "/order"
max_requests = 3
window = 10

print("Testing rate limiter...\n")

for i in range(5):
    allowed = rl.allow_request(ip, route, max_requests, window)
    print(f"Request {i+1}: {'Allowed' if allowed else 'Blocked'}")
    time.sleep(2)

print("\nWaiting for window reset...\n")
time.sleep(5)

allowed = rl.allow_request(ip, route, max_requests, window)
print(f"After reset: {'Allowed' if allowed else 'Blocked'}")
