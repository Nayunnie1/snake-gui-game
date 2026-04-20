# Snake GUI Game

This project is a simple GUI-based Snake game where the player controls a snake that grows larger by eating food. The game is implemented in Python and utilizes a graphical user interface.

## Project Structure

```
snake-gui-game
├── src
│   ├── main.py        # Entry point of the game
│   ├── snake.py       # Contains the Snake class
│   ├── food.py        # Contains the Food class
│   ├── game.py        # Contains the Game class
│   └── gui.py         # Handles the graphical user interface
├── requirements.txt    # Lists the project dependencies
└── README.md           # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd snake-gui-game
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Game

To start the game, run the following command:
```
python src/main.py
```

## Controls

- Use the arrow keys to move the snake (up, down, left, right).
- The snake grows longer each time it eats food.

## Dependencies

This project requires the following Python packages:
- Pygame (or Tkinter, depending on the implementation)

Make sure to install the dependencies listed in `requirements.txt` to ensure the game runs correctly.

## Contributing

Feel free to submit issues or pull requests if you have suggestions or improvements for the game!