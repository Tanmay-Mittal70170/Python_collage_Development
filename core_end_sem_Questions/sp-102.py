sentence=input("enter the sentence")

each_letter={char:sentence.count(char) for char in sentence}
del each_letter[' ']

Words=[]
vowels=["a","e","i","o","u"]
List=sentence.split()
for word in List:
    if (word[0]).lower() in vowels:
        Words.append(word)


print(f"Frequency of the characters are", each_letter)
print(f"Words Starting with Vowels are", Words)