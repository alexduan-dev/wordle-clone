import random
import os
GREEN = "\033[42m"
YELLOW = "\033[43m"
GREY = "\033[100m"
RESET = "\033[0m"

def load_words():
    words = []
    with open("words.txt") as file:
        for line in file:
            word = line.strip()
            if word:
                words.append(word)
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
            
def show_result(guess, result):
    colours = {"correct": GREEN, "present": YELLOW, "absent": GREY}
    row = ""
    for i in range(5):
        row += colours[result[i]] + " " + guess[i].upper() + " " + RESET
    print(row)

def play():
    words = load_words()
    answer = pick_word(words)
    for attempt in range(6):
        guess = get_guess()
        result = check_guess(guess,answer)
        show_result(guess,result)
        if guess == answer:
            print("You win!")
            return True
    print("Better luck next time...")
    print("The answer was", answer)
    return False


def main():
    played, won = load_stats()
    while True:
        result = play()
        played += 1
        if result:
            won += 1
        save_stats(played,won)
        print("Played:",played, "Won:",won)
        again = input("Play again? (y/n):").lower()
        if again != "y":
            break



def save_stats(played,won):
    with open("stats.txt", "w") as file:
        file.write(str(played) + " " + str(won))


def load_stats():
    if os.path.exists("stats.txt"):
        with open("stats.txt") as file:
            text = file.read()
        parts = text.split()
        played = int(parts[0])
        won = int(parts[1])
        return played, won
    else:
        return 0, 0


main()