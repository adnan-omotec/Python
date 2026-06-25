import time
import random
dice=0
p1 = 0
p2 = 0

print("Welcome to Snakes & Ladders")
time.sleep(2)
print("It is a two player game")
time.sleep(2)
print("Each player will get one chance to roll the dice")
time.sleep(2)
print("On touching the snake the player will be taken backward.")
time.sleep(2)
print("On touching the ladder the player will be moved forward")
time.sleep(2)
print("Player who reaches position 100 will be the winner")
time.sleep(2)
print("Happy Playing!!!")
print("Press Enter to start the game")
while True:
    print("Player 1 turn")
    print(input("Press enter to roll the Dice...."))
    time.sleep(3)
    dice=random.randint(1,6)
    print("You have got: ", dice)
    p1 +=dice
    print("You have reached: ",p1)
    if p1>=100:
        print("Player 1 Wins! ")
        break
    if p1==25:
        print("Oops you've been bitten by a Snake :( ")
        p1=5
        print("You have reached ",p1) 
    elif p1==58:
        print("Oops you've been bitten by a Snake :( ")
        p1=28
        print("You have reached ",p1)         
    elif p1==76:
        print("Oops you've been bitten by a Snake :( ")
        p1=20
        print("You have reached ",p1)   
    elif p1==97:
        print("Oops you've been bitten by a Snake :( ")
        p1=57
        print("You have reached ",p1)     
    if p1==11:
        print("Woah ! You've climbed a Ladder ")
        p1=63
        print("You've reached ",p1)    
    elif p1==24:
        print("Woah ! You've climbed a Ladder ")
        p1=57
        print("You've reached ",p1)
    elif p1==65:
        print("Woah ! You've climbed a Ladder ")
        p1=84
        print("You've reached ",p1)
    elif p1==77:
        print("Woah ! You've climbed a Ladder ")
        p1=94
        print("You've reached ",p1)
#Player 2        
    print("Player 2 Turn")
    print(input("Press enter to roll the Dice...."))
    time.sleep(3)
    dice=random.randint(1,6)
    print("You have got: ", dice)
    p2 +=dice
    print("You have reached: ",p2)
    if p2>=100:
        print("Player 2 Wins! ")
        break
    if p2==25:
        print("Oops you've been bitten by a Snake :( ")
        p2=5
        print("You have reached ",p2) 
    elif p2==58:
        print("Oops you've been bitten by a Snake :( ")
        p2=28
        print("You have reached ",p2)         
    elif p2==76:
        print("Oops you've been bitten by a Snake :( ")
        p2=20
        print("You have reached ",p2)   
    elif p2==97:
        print("Oops you've been bitten by a Snake :( ")
        p2=57
        print("You have reached ",p2)     
    if p2==11:
        print("Woah ! You've climbed a Ladder ")
        p2=63
        print("You've reached ",p2)    
    elif p2==24:
        print("Woah ! You've climbed a Ladder ")
        p2=57
        print("You've reached ",p2)
    elif p2==65:
        print("Woah ! You've climbed a Ladder ")
        p2=84
        print("You've reached ",p2)
    elif p2==77:
        print("Woah ! You've climbed a Ladder ")
        p2=94
        print("You've reached ",p2)