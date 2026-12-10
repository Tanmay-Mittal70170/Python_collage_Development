def is_prime_recursive(n, divisor=2):
    if n < 2:
        return False

    # Base case: checked up to sqrt(n) with no factors -> prime
    if divisor * divisor > n:
        return True

    # Found a factor, so not prime
    if n % divisor == 0:
        return False

    # Recursive step: try the next divisor
    return is_prime_recursive(n, divisor + 1)


print(is_prime_recursive(29))  # True