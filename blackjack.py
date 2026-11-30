import pygame
import random

#color variables
green = (0, 110, 50)
white = (255, 255, 255)
black = (0, 0, 0)
blue = (0, 0, 255)
red = (255, 0, 0)
grey = (128, 128, 128)

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Blackjack")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)
largeFont = pygame.font.Font(None, 72)

gameWidth = 800
gameHeight = 600
    
hitButton = pygame.Rect(280, 500, 100, 50)
standButton = pygame.Rect(420, 500, 100, 50)
restartButton = pygame.Rect(350, 500, 100, 50) #instead of looping, use this restart

playerHand = []
dealerHand = []

message = ""

isGameOver = False
playerTurn = True

def dealCard():
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    values = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    suit = random.choice(suits)
    value = random.choice(values)
    return suit, value

def cardValue(value):
    if value in ["J", "Q", "K"]:
        return 10
    if value == "A":
        return 11
    return int(value) 

def calculateScore(hand):
    total = 0
    aces = 0
    for card in hand:
        value = card[1]
        if value == "A":
            aces += 1
            total += 11
        else:
            total += cardValue(value)
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total

def startGame():
    global playerHand, dealerHand, isGameOver, playerTurn
    playerHand = [dealCard(), dealCard()]
    dealerHand = [dealCard(), dealCard()]
    isGameOver = False
    playerTurn = True

def hit():
    global isGameOver, message
    playerHand.append(dealCard())
    if calculateScore(playerHand) > 21:
        isGameOver = True
        message = "Bust! Dealer Wins!"

def stand():
    global isGameOver, message, playerTurn
    playerTurn = False

    while calculateScore(dealerHand) < 17:
        dealerHand.append(dealCard())
        playerScore = calculateScore(playerHand)
        dealerScore = calculateScore(dealerHand)
        if dealerScore > 21:
            isGameOver = True
            message = "Dealer Busts! You Win!"
        elif playerScore > dealerScore:
            isGameOver = True
            message = "You Win!"
        elif dealerScore > playerScore:
            isGameOver = True
            message = "Dealer Wins!"
        else:
            isGameOver = True
            message = "Tie!"

def makeText(text, x, y, fontSize=36, color=white):
    thisFont = pygame.font.Font(None, fontSize)
    image = thisFont.render(text, True, color)
    screen.blit(image, (x, y))

def makeCard(card, x, y):
    pygame.draw.rect(screen, white, (x, y, 80, 110))
    pygame.draw.rect(screen, black, (x, y, 80, 110), 2)

    suit, value = card

    if suit in ["Hearts", "Diamonds"]:
        color = red
    else:
        color = black

    makeText(str(value), x+10, y+10, 32, color)
    makeText(str(suit), x+10, y+50, 32, color)

#make hand

#make buttons

startGame()

gameRunning = True
while gameRunning:
















def game():
    pass
'''
    card1 = [deltSuit[0], deltValue[0]] #player
    upcard = [deltSuit[1], deltValue[1]] #dealer, face up
    card2 = [deltSuit[2], deltValue[2]] #player
    holeCard = [deltSuit[3], deltValue[3]] #dealer, face down

    playerHand = [card1, card2]
    playerSum = deltValue[0] + deltValue[2]
    dealerHand = [upcard, holeCard]
    dealerSum = deltValue[1] + deltValue[3]

    #Begin game
    print("Player Hand: ", playerHand) 
    print("Dealer's Upcard: ", upcard)

    #Gameplay
    choice = input("Would you like to hit or stand? (Enter h or s): ")
    while choice.lower() == 'h':
        newCard = cardHandler.deal()
        playerSum += cardHandler.cardValue(newCard[1])
        playerHand.append(newCard)
        print("Player Hand: ", playerHand)
        if newCard[1] == 'A':  
            aceChoice = input("You drew an ace: Would you like it to be worth 1 or 11? (Enter 1 or 11): ")
            if aceChoice == "1":
                playerSum -= 10  #Equivilent of changing the value of the ace from 11 to 1
        if playerSum > 21:
            print("Bust: Game Over!")
            break
        choice = input("Would you like to hit or stand? (h/s): ")

    #If stand, dealer's portion begins now
    if playerSum <= 21:
        print("Dealer's Hand - Upcard:", dealerHand[0], "Hole Card:", dealerHand[1])

        while dealerSum < 17:
            newCard = cardHandler.deal()
            dealerSum += cardHandler.cardValue(newCard[1])
            dealerHand.append(newCard)
            print("Dealer draws: ", newCard)

        #Determine the winner
        print("Player's Total: ", playerSum)
        print("Dealer's Total: ", dealerSum)

        if dealerSum > 21:
            print("Dealer Bust: You Win!")
        elif playerSum > dealerSum:
            print("You Win!")
        else:
            print("Dealer Wins!")

    pygame.quit()

    pass
'''