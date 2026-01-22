import random as r
player1_pos=0
cnt=0
while(player1_pos<100):
    roll_dice=r.randint(1,6)
    cnt+=1
    choice=r.randint(1,3)
    # 1 = No Play
    # 2 = Ladder
    # 3 = Snake
    
    if(choice==1):
        print(f"The dice was rolled to get {roll_dice} and you have reached 'No Play'")
    elif(choice==2):
        print(f"The dice was rolled to get {roll_dice} and you have reached 'Ladder'")
        if(player1_pos+roll_dice <= 100):
            player1_pos=player1_pos+roll_dice
        else:
            print("Overshoot! Staying in place")
    else:
        print(f"The dice was rolled to get {roll_dice} and you have reached 'Snake'")
        if(player1_pos>roll_dice):
            player1_pos-=roll_dice
        else:
            player1_pos=0
    print(f"Current position: {player1_pos}")
print(" You reached 100! Final position:", player1_pos)
print("The dice was rolled ",cnt," times to reach the winning position")



