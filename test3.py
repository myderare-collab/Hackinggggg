secret_number = 3
guess = 0
trys = 0

while guess != secret_number:
    trys += 1
    guess = int(input("Guess the secret number: "))
    
    if guess == secret_number:
        print("Hell yeah! Congrats.")

    elif guess < secret_number:
        print("Muy bajo!")

    else:
        print("Muy alto!")

if guess == secret_number:
    print(f"Te tomó {trys} intentos")







