# 🎮 TicTacToe-AI (Python + Pygame)

This is a **Tic Tac Toe game** built with **Python** and **Pygame**.  
It includes an **AI opponent powered by the Minimax algorithm** with difficulty levels (Easy, Medium, Hard).

---

## 📸 Screenshots

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)

---

## 🚀 Features

- Play as **X** or **O**
- AI opponent using **Minimax algorithm with Alpha-Beta pruning**
- Three difficulty modes:
  - 🟢 Easy → AI plays random moves mostly
  - 🟡 Medium → Mix of random + smart moves
  - 🔴 Hard → Perfect AI (impossible to beat)
- Graphical User Interface built with **Pygame**
- "Play Again" button to restart the game

---

## 🛠️ Requirements

- Python **3.8+**
- Pygame library

## Install dependencies:

```bash
   pip install pygame

📂 Project Structure
tic_tac_toe_ai/
│── runner.py        # Main game loop with Pygame GUI
│── tictactoe.py     # Game logic + AI (Minimax with difficulty levels)
│── README.md        # Project documentation


▶️ How to Run

1. Clone the repository:
   git clone https://github.com/your-username/tic-tac-toe-ai.git
   cd tic-tac-toe-ai

2. Run the game:
   python runner.py

3. A window will open:
   . Select X or O
   . Select difficulty level (easy, medium, hard)
   . Start playing against the AI!

⚡ How the AI Works
The AI is powered by the Minimax algorithm:
. Evaluates all possible game states.
. Uses Alpha-Beta pruning for efficiency.
. Makes the optimal move depending on difficulty:
   . Hard → Pure Minimax (perfect play, only tie or lose for human).
   . Medium → Mix of smart and random moves.
   . Easy → Mostly random moves (you can win!).

📝 Future Improvements
   . Add score tracking (wins/losses/draws).
   . Add multiplayer (2-player mode).
   . Better graphics and animations.

👨‍💻 Author
   Sandip Kumar Sah


📜 License
This project is licensed under the MIT License – feel free to use and modify it.
```
