import random
playing=True
number=str(random.randint(0,15))
print('I will generate a number from 0 to 15 and you have to guess the number')
print('The game ends when you win')

while playing:
    guess=input('Give me your guess: ')
    if number==guess:
        print('You win the game')
        print('The number was: ',number)
        break
    else:
        print('Your guess is not right try it again')
