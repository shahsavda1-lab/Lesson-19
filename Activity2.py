import random
while True:
    user=input('Enter a choice(rock,paper,scissor): ')
    action=['rock','paper','scissor']
    computer=random.choice(action)
    print(f'you choose {user}, computer choose {computer}')

    if user==computer:
        print(f'both player selected {user}. its a draw')
    elif user=='rock':
        if computer=='scissor':
            print('Rock smashes scissor. You win')
        else:
            print('Paper covers rock.You lose')

    elif user=='paper':
        if computer=='rock':
            print('Paper covers rock. You win')
        else:
            print('Scissor cuts paper.You lose')

    elif user=='scissor':
        if computer=='paper':
            print('Scissor cuts paper. You win')
        else:
            print('Rock smashes scissor.You lose')

    play_again=input('play again? (y/n): ')
    if play_again != 'y':
        break
    