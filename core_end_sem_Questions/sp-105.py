def prime_generator(n):
    count = 0
    current = 2

    while count < n:
        is_prime = True
        for i in range(2, int(current**0.5) + 1):
            if current % i == 0:
                is_prime = False
                break

        if is_prime:
            yield current
            count += 1

        current += 1


number = int(input("enter the number: "))
primes = list(prime_generator(number))
print(primes)