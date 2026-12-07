
start,end=list(map(int, input("enter the list: ").split()))


perfect_number=[]


total=0

for number in range(start,end+1):
    if number<1:
        continue

    divisor_sum=0
    for d in range(1,(number//2)+1):
        if number%d==0:
            divisor_sum+=d
            if divisor_sum>number:
                break

    else:
        if divisor_sum==number:
            perfect_number.append(number)
            total+=number


print(f"perfect numbers are {perfect_number}")
print(f"Number of perfect numbers are {len(perfect_number)}")