import time

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(f"🐾 Pulse: {a}")
        yield a
        a, b = b, a + b
        time.sleep(0.5)

if __name__ == "__main__":
    print("Starting Fib Pulse...")
    list(fibonacci(8))
