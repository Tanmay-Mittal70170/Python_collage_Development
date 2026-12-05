x=1
y=0
n=int(input("enter the number"))

for num in range(n):
    a=x+y
    print(a,end="")
    x=a
    y+=1