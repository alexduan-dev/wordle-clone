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

def get_guess():
    while True:
        word = input("Enter guess").lower()
        if len(word) != 5:
            print("The word must be 5 letters long, please retry")
        elif not word.isalpha():
            print("Letters only please.")
        else:
            return word


guess = get_guess()
print("You guessed:", guess)