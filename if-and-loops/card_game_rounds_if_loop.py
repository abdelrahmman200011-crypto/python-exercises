player1_score = 0
player2_score = 0


while player1_score < 3 and player2_score < 3:
    winner = input("Enter the winner of the round (1 for player 1, 2 for player 2): ")
    
    if winner == "1":
        player1_score += 1
    elif winner == "2":
        player2_score += 1
    else:
        print("Invalid input, please enter 1 or 2.")
        
    print("Current score - Player 1: " + str(player1_score) + " | Player 2: " + str(player2_score))
    print("-" * 30)

if player1_score == 3:
    print("The final winner is Player 1!")
else:
    print("The final winner is Player 2!")