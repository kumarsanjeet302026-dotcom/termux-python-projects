import random

secret = random.randint(1, 10)
guess = 0

while guess != secret:
    guess = int(input("1 se 10 ke beech number guess karo: "))

    if guess == secret:
        print("🎉 Sahi guess! Tum jeet gaye!")
    else:
        print("Galat guess, phir try karo.")
