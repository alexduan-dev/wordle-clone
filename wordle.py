import random


def load_words():
    words = []
    with open("words.txt") as file:
        for line in file:
            words.append(line.strip())
    return words
    

def pick_word(words):
    return random.choice(words)
    



def get_guess():
    while True:
        word = input("Enter guess: ").lower()
        if len(word) != 5:
            print("The word must be 5 letters long, please retry")
        elif not word.isalpha():
            print("Letters only please.")
        else:
            return word

def check_guess(guess, answer):
    # work out the result for each letter
    result =["absent"] * 5
    seen = list(answer)
    for i in range(5):
        if guess[i] == answer[i]:
            result[i] = "correct"
            seen.remove(guess[i])
    for i in range (5):
        if result[i] != "correct":
            if guess[i] in seen:
                result[i] = "present"
                seen.remove(guess[i])
    return result
            




words = load_words()
answer = pick_word(words)
print(answer)


guess = get_guess()
print("You guessed:", guess)