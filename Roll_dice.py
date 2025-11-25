import random
def roll_dice_with_range(min_val, max_val):
    return random.randint(min_val, max_val)
def play_turn(player_idx, player_scores):
    print("\n-----------------------------------")
    print(f"Player {player_idx + 1} turn begins!")
    print("Total score so far:", player_scores[player_idx])
    print("-----------------------------------")
    current_score = 0  
    rolling = True
    while rolling:
        choice = input("Roll dice? (y to roll, anything else to hold): ").lower()
        if choice != "y":
            print("You chose to hold. Ending your turn.")
            rolling = False
            continue
        dice_value = roll_dice_with_range(1, 6)  # tung xúc xắc 1-6
        print("You rolled:", dice_value)
        if dice_value == 1:
            print("Oops! Rolled a 1. Turn lost!")
            current_score = 0
            rolling = False
        else:
            current_score += dice_value
            print("Current turn score:", current_score)
            print("Total score if held now would be:", player_scores[player_idx] + current_score)
    player_scores[player_idx] += current_score
    print("Turn ended. New total score for Player", player_idx + 1, ":", player_scores[player_idx])
    print("-----------------------------------\n")
    return current_score  
while True:
    players = input("Enter the number of players (2 - 4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must be between 2 - 4 players.")
    else:
        print("Invalid, try again.")
max_score = 50
player_scores = [0] * players
game_over = False
while not game_over:
    for idx in range(players):
        gained = play_turn(idx, player_scores)
        if player_scores[idx] >= max_score:
            game_over = True
            break
winner_score = max(player_scores)
winner_idx = player_scores.index(winner_score)
print("\n====================================")
print(f"🏆 Player {winner_idx + 1} wins with {winner_score} points!")
print("====================================")
