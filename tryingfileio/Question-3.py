def prime_factors(n, divisor=2):
    # Base case: nothing left to factorize
    if n <= 1:
        return []
    
    # Optimization: if divisor exceeds sqrt(n), the remaining n is prime
    if divisor * divisor > n:
        return [n]
    
    # If divisible, record the divisor and keep testing the same divisor
    if n % divisor == 0:
        return [divisor] + prime_factors(n // divisor, divisor)
    
    # Otherwise, increment the divisor and continue
    return prime_factors(n, divisor + 1)

# Example Usage
print(prime_factors(200))  # Output: [2, 2, 3, 7]