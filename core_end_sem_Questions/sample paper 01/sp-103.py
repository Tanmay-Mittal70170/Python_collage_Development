def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


count = int(input("enter the number of integers: "))
factorial_list = []

for _ in range(count):
    num = int(input("enter the number: "))
    if num < 0:
        print("Negative number ka factorial defined nahi hai, skip kar rahe hain.")
        continue
    factorial_list.append(factorial(num))

print(factorial_list)