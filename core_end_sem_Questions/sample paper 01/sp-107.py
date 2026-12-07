number=int(input("enter the number"))

for num in range(1,number+1):
    if num%3==0 and num%2!=0:
        print("Numbers are",num,end=" ")
    elif num%5==0:
        continue
    elif num%10==0:
        break
    elif num%2==0 and num%3==0:
        pass

    