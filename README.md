# Snake Game

A classic Snake game built from scratch in Python using the built-in `turtle` graphics module.

## Screenshot

![Snake Game Screenshot](docs/screenshot_1.png)
![Snake Game Screenshot](docs/screenshot_2.png)


## Features

- Classic snake movement with arrow-key controls
- Snake grows by one segment each time it eats food
- Food spawns at random positions on the screen
- Live score tracking, displayed on screen
- Game over on collision with the wall or the snake's own body
- Pause and resume with the spacebar, with an on-screen "PAUSED" message
- Selectable difficulty (easy / medium / hard) at game start, which controls game speed

## Technologies Used

- **Python 3**
- **`turtle`** — Python's built-in graphics library, used for rendering and keyboard input

No external dependencies or third-party libraries are required.

## How to Run the Project

1. Make sure Python 3 is installed on your machine.
2. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd <repo-folder>
   ```
3. Run the game:
   ```bash
   python main.py
   ```
4. When prompted, type `easy`, `medium`, or `hard` to set the game speed (or press Enter/close the prompt to use the default speed).

## Project Structure

```
.
├── main.py         # Game class: game loop, collision detection, pause/difficulty logic
├── snake.py        # Snake class: segment creation, movement, and direction control
├── food.py         # Food class: spawns and relocates food on the screen
├── scoreboard.py   # Scoreboard class: score display, pause message, game over message
└── README.md
```

## Key Concepts Learned

- Structuring a project into multiple classes with single responsibilities (`Snake`, `Food`, `Scoreboard`, `Game`) instead of one large script
- Managing a game loop with manual screen updates (`screen.tracer(0)` + `screen.update()`) for smoother, controlled rendering
- Event-driven input handling with `screen.onkey()`
- Basic collision detection using distance and coordinate boundary checks
- Iteratively refactoring code as a project grows (e.g., extracting repeated logic into helper methods, replacing index-based references like `segments[0]` with a named `head` attribute)
- Writing focused, incremental Git commits that separate features from refactors

## Future Improvements

- Restart/replay option after game over, instead of having to relaunch the script
- Persistent high score, saved between sessions
- Speed increasing gradually as the score grows, rather than being fixed per difficulty
- Automated tests for core logic (movement, collision, growth)
