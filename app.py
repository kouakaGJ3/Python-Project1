fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]

def word_count(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return(counts)
print(word_count(fruits))
