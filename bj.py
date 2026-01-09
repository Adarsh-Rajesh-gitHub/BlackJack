import random
import dataclasses


deck = []
player = []

def makeDeck() -> [int | str]:
    nums = []
    for i in range(2, 11): nums.append(i)
    nums.append('J')
    nums.append('Q')
    nums.append('K')
    nums.append('A')
    nums = nums*4
    random.shuffle(nums)
    return nums

def score(cards: [int | str]) -> int:  
    s = 0
    ct = 0
    for card in cards: 
        if card == 'A':
            ct+=1
            continue
        elif isinstance(card, str): s+=10
        else: s+=card
    while ct > 0:
        if s > 10: 
            s+=1
        else:
            s+=11
        ct-=1
    return s
    
def dealer() -> int:
    global deck
    points = 0
    dealer = []
    while points < 17:
        dealer.append(deck.pop(0))
        points = score(dealer)
    return points


def game() -> None:
    global deck
    global player
    deck = makeDeck()
    player.append(deck.pop(0))
    player.append(deck.pop(0))
    playerScore = score(player)
    while playerScore < 21:
        choice = ''
        while choice != 'hit' and choice != 'stand':
            choice = input(f'hit or stand, you current count is {playerScore}: ').lower()
            if choice != 'hit' and choice != 'stand': print('type either hit or stand: ')
        if choice == 'hit': 
            card = deck.pop(0)
            print(f'you hit {card}')
            if card == 'A':
                print('your score will be recorded as whatever is more advantageous at the current point, but A can change value')
            player.append(card)
            playerScore = score(player)
        elif choice == 'stand': break
    if playerScore > 21: 
        print(f'you bust with {playerScore}')
        return
    deal =  dealer() 
    if deal > 21: 
        print(f'dealer busts with {deal}')
        return
    elif deal == playerScore:
        print(f'push both you and the dealer have {deal}')
        return
    elif playerScore > deal:
        print(f'you win over the dealer\'s {deal} with {playerScore}')
        return
    else:
        print(f'dealer wins over your score of {playerScore} with {deal}')

game()