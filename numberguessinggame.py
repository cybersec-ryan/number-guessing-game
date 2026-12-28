import random

def random_number(highest):
    return random.randint(1,highest)

def enter_guess(highest):
    while True:
        try:
            user_guess = int(input(f'Guess a number between 1 and {highest}: '))
            return user_guess
        except ValueError:
            print('Invalid input! Please try again. ')

def difficulty():
    while True:
        difficult = input('Choose a difficulty, easy, medium, or hard: ').casefold()
        if difficult in ['easy', 'medium', 'hard']:
            return difficult
        print('Please enter a difficulty: easy, medium, or hard ')

def high_score(guesscount, best_score):
    if best_score is None or guesscount < best_score:
        best_score = guesscount
    print(f'Your high score is {best_score}.')
    return best_score

def welcome():
    print('Welcome to the Number Guessing Game!')


def main():
    welcome()
    best_score = None
    while True:
        option = input('Press enter to continue... Or exit to quit. ' )
        if option.casefold() == 'exit':
            break
        else:
            user_difficulty = difficulty()
            if user_difficulty.casefold() == 'easy':
                highest = 10
            elif user_difficulty.casefold() == 'medium':
                highest = 100
            elif user_difficulty.casefold() == 'hard':
                highest = 1000
            randomequals = random_number(highest)
            guesscount = 1
            user_guess = enter_guess(highest)
            while user_guess != randomequals and guesscount < 7:
                if user_guess > randomequals:
                    print('You guessed too high! ')
                    guesscount += 1
                    user_guess = enter_guess(highest)
                elif user_guess < randomequals:
                    print('You guessed too low! ')
                    guesscount += 1
                    user_guess = enter_guess(highest)
            if user_guess != randomequals:
                print(f'You have failed to get it within 7 guesses. The number was {randomequals}.')
            elif guesscount == 1:
                print(f'You guessed correctly in {guesscount} guess!')
                best_score = high_score(guesscount, best_score)
            else:
                print(f'You guessed correctly in {guesscount} guesses!')
                best_score = high_score(guesscount, best_score)
if '__main__' == __name__:
    main()