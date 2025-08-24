import random

# Função que distribui a carta de maneira aleatória
def buy_cards(cards):
    card_choise = random.choice(cards)
    return card_choise

# Função que distribui as mãoes, todos com 2 cartas inicialmente
def deal_the_deck(cards, hand_user, hand_dealer):
    if not hand_user and not hand_dealer:
        hand_user.append(buy_cards(cards))
        hand_dealer.append(buy_cards(cards))
        hand_user.append(buy_cards(cards))
        hand_dealer.append(buy_cards(cards))

    elif sum(hand_dealer) >= 17:
        hand_user.append(buy_cards(cards))

    else:
        hand_user.append(buy_cards(cards))
        hand_dealer.append(buy_cards(cards))

    return hand_user, hand_dealer

# Criar lógica para contar a pontuação e considerar a lógica o As
def score(hand_user, hand_dealer):

    hands = []
    hands.append(hand_user)
    hands.append(hand_dealer)

    def check_score(hands):
        for i in range(len(hands)):
            score = sum(hands[i])
            if score > 21 and 11 in hands[i]:
                index = hands[i].index(11)
                hands[i][index] = 1
        
        return hands
    
    hands = check_score(hands)
    score_user = sum(hands[0])
    score_dealer = sum(hands[1])

    return score_user, score_dealer

def round_check(score_user, score_dealer, have_a_winner):
    if (score_user == 21):
        print("21!!! O usuário fez 21 e ganhou!!!")
        have_a_winner = True

    elif(score_dealer == 21):
        print("21!!! O Dealer fez 21 e ganhou!!!")
        have_a_winner = True
    
    elif (score_user == 21 and score_dealer == 21) or (score_user > 21 and score_dealer > 21):
        print("Empate!")
        have_a_winner = True
    # Arrumar as lógicas de vencer
    elif score_user == 21 and score_dealer <= 21:
        print("Vitória do usuário!")
        have_a_winner = True

    elif score_user <= 21 and score_dealer == 21:
        print("Vitória do dealer!")
        have_a_winner = True

    elif score_user <= 21 and score_dealer >= 21:
        print("O Dealer estourou, vitória do usuário!")
        have_a_winner = True

    elif score_user >= 21 and score_dealer <= 21:
        print("O Usuário estourou, vitória do Dealer!")
        have_a_winner = True

    return have_a_winner

def hit_or_stand(score_user, score_dealer, have_a_winner):    
    while True:
        stay = input("Deseja continuar? S/N ").strip().upper()
        if stay.upper() == 'S':
            print("-----------------------------------------------")
            return True
        elif stay.upper() == 'N':
            
            if score_user > score_dealer:
                print("Vitória do usuário!")

            elif score_dealer > score_user:
                print("Vitória do Dealer!")
    
            else:
                print("Empate!")

            return False
        else:
            print("Por favor digite 'S' para sim e 'N' para não!")



def play_the_game(have_a_winner, cards, hand_user, hand_dealer):
    print("Bem vindo ao blackjack!")
    hand_user, hand_dealer = deal_the_deck(cards, hand_user, hand_dealer)
    score_user, score_dealer = score(hand_user, hand_dealer)

    print(f'Mão usuário: {hand_user}')
    print(f'Pontuação usuário: {score_user}')

    print("---------------------------------------------")

    print(f'Mão Dealer: {hand_dealer}')
    print(f'Pontuação dealer: {score_dealer}')
    have_a_winner = round_check(score_user, score_dealer, have_a_winner)
    
    # Criar a lógica para o delar não comprar se tiver 17 ou mais
    # Criar a lógica para, se o usuário desejar parar, o jogo continuar e realizar o check da pontuação

    if have_a_winner == False:
        if not hit_or_stand(score_user, score_dealer, have_a_winner):
            have_a_winner = True


    return have_a_winner

have_a_winner = False
# Não remover cartas da lista, possuem mesma probabilidade de serem retiradas e o dealer é co computador
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
hand_user = []
hand_dealer = []
while not have_a_winner:
    have_a_winner = play_the_game(have_a_winner, cards, hand_user, hand_dealer)
