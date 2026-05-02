import random 
wins=0
losses=0 
draw=0
round=1
print("Welcome to the Rock Paper Scissors Game .")
inp=int(input("Enter how many rounds you wanna play : "))
snake=["ROCK","PAPER","SCISSORS"]
for i in range(inp):
    print("\nRock ! Paper ! Scissors !")
    minp=int(input("Quickly enter your guess : \nPress 1 for Rock\nPress 2 for Paper\nPress 3 for Scissors"
    "\nEnter your guess: "))
    for ip in range(3):
        if(minp-1==ip):
            data=snake[ip]
            print("you choose : ",data)
        else: continue 
    comin=random.choice(snake)
    if(data==snake[0] and comin==snake[2]):
        print("You won ! i choose Scissors .")
        wins=wins+1
    elif(data==snake[2] and comin==snake[0]):
        print("You win ! i choose Rock .")
        wins=wins+1
    elif(data==snake[0] and comin==snake[1]):
        print("You lost ! i choose paper .")
        losses=losses+1
    elif(data==snake[1] and comin==snake[0]):
        print("You won ! i choose Rock  .")
        wins=wins+1
    elif(data==snake[2] and comin==snake[1]):
        print("You won ! i choose Paper .")
        wins=wins+1 
    elif(data==snake[1] and comin==snake[2]):
        print("You lost ! i choose Scissors .")
        losses=losses+1
    elif(data==comin):
        print(f"Draw.i choose {comin}")
        draw=draw+1 
    while(True):
        if(i<inp-1):
            b=input("Ready for next round ? Press Enter")
            if(b==""):
                break 
        else: break 
print(f"\nGame Over ! Lets see the scores :\nTotal Wins: {wins}\nTotal Losses: {losses}\nTotal Draws: {draw}")
print("\nThank you for playing the game ! See you later :)")




