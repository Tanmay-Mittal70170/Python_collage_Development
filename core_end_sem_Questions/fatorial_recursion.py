number=int(input("enter the number"))

def fact(number):
    if number<0:
        return None
    if number==0 or number==1:
        return 1
    return number*fact(number-1)


print(fact(number))