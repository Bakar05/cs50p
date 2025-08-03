import random

def guess_game(num):
    while True:
        try:
            guess = int(input("Guess: "))

            if guess < 1:
                continue

            if guess > num:
                print("Too large!")
            elif guess < num:
                print("Too small!")
            else:
                print("Just right!")
                break
                
        except ValueError:
            pass

n = int(input("Level: "))
num = random.randint(1, n)
guess_game(num)