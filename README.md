# 🎲 Pig Dice Game (Python)

A simple console dice game for 2-4 players.  
Players take turns rolling a dice to reach **50 points**. Rolling a **1** ends the turn and loses points accumulated that turn. The first to reach 50 wins.

---

## 🎮 How to Play
1. Run the game in terminal.
2. Enter number of players (2-4).
3. On your turn:
   - Enter `y` to roll.
   - Enter anything else to hold and keep current points.
4. Rolling a **1** resets your turn points to 0.
5. First player to reach **50 points** wins.

---

## 📁 Files
- `dice_game.py` – main Python code.
- `README.md` – this file.

---

## ▶️ Run
```bash
python3 dice_game.py
🧠 How It Works

roll_dice_with_range(min_val, max_val) – roll dice between min and max.

play_turn(player_idx, player_scores) – handles a player’s turn.

player_scores list tracks total scores.

Main loop continues until someone reaches 50.

Winner is displayed at the end.

✨ Future Improvements

Add AI players.

Allow custom target score.

Add graphical interface with pygame. 
Author

Nguyen Chi Phuc, 2025
