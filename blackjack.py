import pygame
import random

#color variables
green = (51, 196, 90)
white = (255, 255, 255)
black = (0, 0, 0)
blue = (0, 0, 255)
red = (255, 0, 0)
grey = (128, 128, 128)

pygame.init()

gameHeight = 800
gameWidth = 800
  
screen = pygame.display.set_mode((gameHeight, gameWidth))
pygame.display.set_caption("Blackjack")

background = pygame.image.load("tableBackground.png").convert()
background = pygame.transform.scale(background, (gameWidth, gameHeight))
startBackground = pygame.image.load("startBackground.png").convert()
startBackground = pygame.transform.scale(startBackground, (gameWidth, gameHeight))
cardBack = pygame.image.load("cardBack.jpg").convert()
cardBack = pygame.transform.scale(cardBack, (80, 110))

clock = pygame.time.Clock()
    
hitButton = pygame.Rect(280, 550, 100, 50)
standButton = pygame.Rect(420, 550, 100, 50)
restartButton = pygame.Rect(350, 500, 100, 50) #instead of looping, use this restart

playerHand = []
dealerHand = []

message = ""

isGameOver = False
playerTurn = True
payoutGiven = False

def dealCard():
    suits = ["H", "D", "C", "S"]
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
        aces -= 1
        total -= 10
    return total

def startGame():
    global playerHand, dealerHand, isGameOver, playerTurn, message, payoutGiven
    playerHand = [dealCard(), dealCard()]
    dealerHand = [dealCard(), dealCard()]
    isGameOver = False
    playerTurn = True
    message = ""
    payoutGiven = False

def hit():
    global isGameOver, message
    playerHand.append(dealCard())
    if isGameOver:
        return
    if calculateScore(playerHand) > 21:
        isGameOver = True
        message = "Bust! Dealer Wins!"
        calculatePayout()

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

    calculatePayout() 

def makeText(text, x, y, fontSize=36, color=white):
    thisFont = pygame.font.Font(None, fontSize)
    image = thisFont.render(text, True, color)
    screen.blit(image, (x, y))

def makeSymbol(text, x, y, fontSize=36, color=white):
    thisFont = pygame.font.SysFont("arial", fontSize)
    image = thisFont.render(text, True, color)
    screen.blit(image, (x, y))

def makeCard(card, x, y):
    pygame.draw.rect(screen, white, (x, y, 80, 110))
    pygame.draw.rect(screen, black, (x, y, 80, 110), 2)

    suit, value = card

    if suit in ["H", "D"]:
        color = red
    else:
        color = black

    makeText(str(value), x+10, y+10, 32, color)

    if suit == "H":
        makeSymbol("♥", x+32, y+40, 32, color)
    elif suit == "D":
        makeSymbol("♦", x+32, y+40, 32, color)
    elif suit == "C":
        makeSymbol("♣", x+32, y+40, 32, color)
    elif suit == "S":
        makeSymbol("♠", x+32, y+40, 32, color)

def makeHand(hand, y, hideSecondCard=False):
    for i, card in enumerate(hand):
        x = 150 + i * 100
        if hideSecondCard and i == 1:
            pygame.draw.rect(screen, blue, (x, y, 80, 110))
            screen.blit(cardBack, (x, y))
            pygame.draw.rect(screen, white, (x, y, 80, 110), 2)
        else:
            makeCard(card, x, y)

def makeButtons():
    if not isGameOver and playerTurn:
        pygame.draw.rect(screen, grey, hitButton)
        pygame.draw.rect(screen, red, standButton)
        makeText("Hit", hitButton.x + 32, hitButton.y + 10, 36, black)
        makeText("Stand", standButton.x + 14, standButton.y + 10, 36, black)
    elif isGameOver:
        pygame.draw.rect(screen, grey, restartButton)
        makeText("Restart", restartButton.x + 6, restartButton.y + 10, 36, black)

def welcomeScreen():
    screen.blit(startBackground, (0, 0))
    startButton = pygame.Rect(250, 400, 300, 100)
    pygame.draw.rect(screen, grey, startButton)
    makeText("Click to Start", 300, 430, 48, white)
    pygame.display.flip()
    return startButton

def bettingScreen():
    screen.blit(background, (0,0))
    makeText("Place Your Bet", 250, 200, 58, white)
    makeText("Current Chips: " + str(playerChips), 250, 300, 48, white)
    makeText("Current Bet: " + str(betAmount), 250, 400, 48, white)

    pygame.draw.rect(screen, green, betIncreaseButton)
    makeText("+1", betIncreaseButton.x + 25, betIncreaseButton.y + 10, 36, black)
    pygame.draw.rect(screen, red, betDecreaseButton)
    makeText("-1", betDecreaseButton.x + 25, betDecreaseButton.y + 10, 36, black)
    pygame.draw.rect(screen, grey, confirmBetButton)
    makeText("Confirm Bet", confirmBetButton.x + 28, confirmBetButton.y + 10, 36, black)
    pygame.display.flip()

def calculatePayout():
    global playerChips, payoutGiven
    if payoutGiven:
            return
    if message == "You Win!" or message == "Dealer Busts! You Win!":
        playerChips += betAmount * 2
    elif message == "Tie!":
        playerChips += betAmount

playerChips = 100
betAmount = 0

betIncreaseButton = pygame.Rect(300, 450, 80, 50)
betDecreaseButton = pygame.Rect(420, 450, 80, 50)
confirmBetButton = pygame.Rect(300, 550, 200, 50)

gameStage = "welcome"

gameRunning = True
while gameRunning:
    screen.blit(background, (0, 0))
    if gameStage == "welcome":
        startButton = welcomeScreen()
    elif gameStage == "betting":
        bettingScreen()
    elif gameStage == "game" or gameStage == "over":
        
        #make dealer
        makeText("Dealer's Hand", 150, 50, 36, white)
        makeHand(dealerHand, 100, hideSecondCard=playerTurn)

        if not playerTurn or isGameOver:
                dealerScore = calculateScore(dealerHand)
                makeText("Dealer's Score: " + str(dealerScore), 150, 220, 36, white)

        #make player
        makeText("Your Hand", 150, 300, 36, white)
        makeHand(playerHand, 350)
        playerScore = calculateScore(playerHand)
        makeText("Player's Score: " + str(playerScore), 150, 470, 36, white)

        messageBox = pygame.Rect(0, 650, 800, 75)
        pygame.draw.rect(screen, grey, messageBox)
        if message:
             makeText(message, 50, 670, 48, white)
    
        makeButtons() 

    #player interactions
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if gameStage == "welcome":
                if startButton.collidepoint(event.pos):
                    betAmount = 0
                    gameStage = "betting"
            elif gameStage == "betting":
                if betIncreaseButton.collidepoint(event.pos):
                    if betAmount + 1 <= playerChips:
                        betAmount += 1
                elif betDecreaseButton.collidepoint(event.pos):
                    if betAmount - 1 >= 0:
                        betAmount -= 1
                elif confirmBetButton.collidepoint(event.pos):
                    if betAmount > 0:
                        playerChips -= betAmount
                        startGame()
                        gameStage = "game"
            elif gameStage == "game":
                if not isGameOver and playerTurn:
                    if hitButton.collidepoint(event.pos):
                        hit()
                    elif standButton.collidepoint(event.pos):
                        stand()
                if isGameOver:
                    gameStage = "over"
            elif gameStage == "over":
                if restartButton.collidepoint(event.pos):
                    if playerChips > 0:
                        betAmount = 0
                        gameStage = "betting"
                    else:
                        gameStage = "welcome"
                        playerChips = 100
       
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
