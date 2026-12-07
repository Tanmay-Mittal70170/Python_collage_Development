count = int(input("enter the number: "))

words_list = []
for _ in range(count):
    word = input("enter the word: ")
    words_list.append(word)

# Har word ko uppercase mein badalna
upper_words = list(map(str.upper, words_list))

# Un words ko filter karna jinki length 3 se zyada ho
long_words = list(filter(lambda w: len(w) > 3, words_list))

print("Uppercase words:", upper_words)
print("Words with length > 3:", long_words)