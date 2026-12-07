# CIS1051-FinalProject: Blackjack
OVERVIEW VIDEO: https://youtu.be/G9qzTTfmF4o 

This is a simple blackjack game simulator built using Python and Pygame in VS Code. The game allows the user to place a bet, with a defualt starting numebr of 50 chips, and recieve twice the value of their bet if they win, the value of the bet if there is a tie, and losing the value of their bet if they loose. Due to time limitations, there are not any other payout senarios available, though this would be a feature I would want to implement. The user is not able to bet more than they have nor a negative wager. If the user looses their entire quantity of chips, the game is over and will return to the start screen. 

As is the case with the card game, users are able to initialy see one of the two cards from the dealer and their own initial two cards. If they hit, another card will be added to their hand and their total will be altered to reflect the new card. Aces can be valued at either 11 or 1 points, and this game automatically chooses the highest possible value without a bust. Should a user draw until they bust, the round will end and the user looses their bet. If the user stands, the game will move on to determining the dealer's score and drawling as per the rules of traditional blackjack. 

This was the first time I attempted to create a user interface from scratch. Doing so was a bit of a learning curve, but creating this simple interface was not overly challenging, though I wish I had the ability to make it look a bit more professional.

AI was used to assist in corectly implementing the payout logic and initial setup of the Pygame display window, two of the main challenges that I had while creating this project. 