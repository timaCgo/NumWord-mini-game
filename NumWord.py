import random
from nltk.corpus import wordnet as wn
from colorama import Fore, Style


# len numbers func
def get_random_length():
    length = random.randint(3, 6)

    return length


# len numbers func
def get_random_num(length):
    digits = []

    for _ in range(length):
        tmp = str(random.randint(1, 9))

        if tmp not in digits:
            digits.append(tmp)

    return ''.join(digits)


def get_random_word():
    words = [
        w for w in wn.words()
        if "_" not in w and "-" not in w and w.isalpha() and len(w) == 5
    ]
    return random.choice(words)


# choise game (number or word) func
def choose_game():
    while True:
        question = input("Do you want to play with numbers(n) or words(w)? ")

        if question.lower() == "n":
            return "n"

        elif question.lower() == "w":
            return "w"

        else:
            print("wrong only number(n) or word(w): ")


# compare guess number or word and paints green or yellow
def compare_guess(secret, guess, length):
    used_secret = [False] * length
    used_guess = [False] * length
    colored_result = [''] * length

    for i in range(length):
        if guess[i] == secret[i]:
            colored_result[i] = Fore.GREEN + guess[i] + Style.RESET_ALL
            used_secret[i] = True
            used_guess[i] = True

    for i in range(length):
        if used_guess[i]:
            continue

        for j in range(length):
            if not used_secret[j] and guess[i] == secret[j]:
                colored_result[i] = Fore.YELLOW + guess[i] + Style.RESET_ALL
                used_secret[j] = True
                used_guess[i] = True
                break

    for i in range(length):
        if not colored_result[i]:
            colored_result[i] = guess[i]

    print(''.join(colored_result))

    return guess == secret


def get_guess(mode, length):
    if mode == "number":
        return input(f"{length} digit: ")
    return input("Word: ").lower()


def is_valid_guess(guess, mode, length):
    if len(guess) != length:
        return False

    if mode == "number" and not guess.isdigit():
        return False

    if mode == "word" and not guess.isalpha():
        return False

    return True


def play_rounds(secret, mode):
    length = len(secret)
    attempts = length + 2

    for _ in range(attempts):
        guess = get_guess(mode, length)

        if not is_valid_guess(guess, mode, length):
            print("Invalid input")
            continue

        if compare_guess(secret, guess, length):
            print("Congratulations!!!")
            return

    print("Loss")
    print(f"The correct option {secret}")


def main():
    choise = choose_game()

    if choise == "n":
        length = get_random_length()
        secret = get_random_num(length)
        play_rounds(secret, "number")
    else:
        random_word = get_random_word()
        play_rounds(random_word, "word")


if __name__ == "__main__":
    main()
