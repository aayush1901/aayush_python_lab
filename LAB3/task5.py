import math
import random

def isprime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

x = random.randint(1, 101)
print(f"Random number between 1 and 100: {x}")
y = isprime(x)
if y:
    print(f"{x} is a prime number.")
else:
    print(f"{x} is not a prime number.")