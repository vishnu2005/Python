
import random as r

player1_pos = 0
player2_pos = 0
cnt = 0 

while player1_pos < 100 and player2_pos < 100:
    cnt += 1

    # ----- Player 1 turn -----
    roll_dice1 = r.randint(1, 6)
    choice1 = r.randint(1, 3)
    # 1 = No Play, 2 = Ladder, 3 = Snake
    
    if choice1 == 1:
        print(f"[P1] Dice: {roll_dice1} → 'No Play'")
    elif choice1 == 2:
        print(f"[P1] Dice: {roll_dice1} → 'Ladder'")
        if player1_pos + roll_dice1 <= 100:
            player1_pos += roll_dice1
        else:
            print("[P1] Overshoot! Staying in place")
    else:
        print(f"[P1] Dice: {roll_dice1} → 'Snake'")
        if player1_pos > roll_dice1:
            player1_pos -= roll_dice1
        else:
            player1_pos = 0

    print(f"Current position of player-1: {player1_pos}")
    if player1_pos == 100:
        print("Player-1 reached 100! Final position:", player1_pos)
        break

    # ----- Player 2 turn -----
    roll_dice2 = r.randint(1, 6)
    choice2 = r.randint(1, 3)
    # 1 = No Play, 2 = Ladder, 3 = Snake
    
    if choice2 == 1:
        print(f"[P2] Dice: {roll_dice2} → 'No Play'")
    elif choice2 == 2:
        print(f"[P2] Dice: {roll_dice2} → 'Ladder'")
        if player2_pos + roll_dice2 <= 100:
            player2_pos += roll_dice2
        else:
            print("[P2] Overshoot! Staying in place")
    else:
        print(f"[P2] Dice: {roll_dice2} → 'Snake'")
        if player2_pos > roll_dice2:
            player2_pos -= roll_dice2
        else:
            player2_pos = 0

    print(f"Current position of player-2: {player2_pos}")
    if player2_pos == 100:
        print("Player-2 reached 100! Final position:", player2_pos)
        break

print("Rounds played:", cnt)
