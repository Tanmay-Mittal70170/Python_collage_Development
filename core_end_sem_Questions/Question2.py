words=input("enter the words").split()

Total_Words= sorted(set(words))

Dictionary_Length={w: len(w) for w in Total_Words}


Max=0

for key, value in Dictionary_Length.items():
    if value>Max:
        Max=value
        print("Largest Word is",key)


letters={word[0] for word in Total_Words}
print(letters)