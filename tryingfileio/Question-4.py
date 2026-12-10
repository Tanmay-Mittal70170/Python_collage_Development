def is_prime(n, divisor=2):
    if n < 2:
        return False
    if divisor * divisor > n:
        return True
    if n % divisor == 0:
        return False
    return is_prime(n, divisor + 1)


def sum_primes(start, end):
    # Base case: range exhausted
    if start > end:
        return 0

    # Include start if prime, otherwise add 0
    current = start if is_prime(start) else 0
    return current + sum_primes(start + 1, end)


# Example Usage
print(sum_primes(10, 20))  # 11 + 13 + 17 + 19 = 60