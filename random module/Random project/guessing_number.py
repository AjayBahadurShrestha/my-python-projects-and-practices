from random import randint

random_number = randint(1, 100)
attempt = 0

while True:
    guess = int(input('Enter any number to guess: '))
    attempt += 1
    
    if guess == random_number:
        print('--' * 30)
        print("Congratulations! You have guessed the number successfully.")
        break
    elif guess < random_number:
        print('Sorry!! Try again')
        print('Random number is greater than your guess...')
    else:
        print('Sorry!! Try again')
        print('Random number is smaller than your guess...')

print(f'Total attempts taken: {attempt}')
