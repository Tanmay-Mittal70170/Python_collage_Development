total_lines = 0
total_words = 0
frequency = {}

with open("notes.txt", "r") as f:
    for line in f:
        total_lines += 1
        for raw_word in line.lower().split():
            word = raw_word.strip(".,;!?")
            if word:
                total_words += 1
                frequency[word] = frequency.get(word, 0) + 1

top3 = sorted(frequency.items(), key=lambda x: x[1], reverse=True)[:3]

print("Total lines:", total_lines)
print("Total words:", total_words)
print("Top 3 words:", top3)