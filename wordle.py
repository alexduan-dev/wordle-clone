import random


def load_words():
    words = []
    with open("words.txt") as file:
        for line in file:
            words.append(line.strip())
    return words
    

def pick_word(words):
    return random.choice(words)
    

words = load_words()
answer = pick_word(words)
print(answer)

