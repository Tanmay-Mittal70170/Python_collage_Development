
def factorial(n):
    try:
        if not n.isdigit():
            raise TypeError

        n = int(n)

        if n < 0:
            raise ValueError

    except (ValueError, TypeError):
        print("Your input is wrong")
        return

    if n == 0 or n == 1:
        return 1

    return n * factorial(str(n-1))


n = input("Enter the number: ")

print(factorial(n))
