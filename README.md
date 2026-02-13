# The Maze

A 2D maze game built with `pygame`, where you avoid an enemy, collect bombs, use a teleporter, and find the exit.

## About the game
- Start menu with `START`, `RULES`, and `QUIT` buttons.
- One fixed maze with random starting positions for the player and the enemy (on walkable tiles).
- An enemy that chases the player using the shortest path (BFS).
- Collectible bombs (`B`) used to destroy walls.
- A one-time teleporter (`T`).
- Timer and sound effects for background music, item pickup, teleport, win, and loss.

## Controls
- Move: `Arrow keys`.
- Destroy a wall: hold `Left Shift` + `W/A/S/D` (consumes 1 bomb).
- Menu navigation: mouse.

## Goal and rules
- Your goal is to reach the exit `*`.
- Walls `#` block movement unless destroyed with a bomb.
- Stepping on `B` gives +1 bomb.
- Stepping on `T` teleports you to a random empty tile, then the teleporter disappears.
- If the enemy catches you:
  - if you have at least 1 bomb, you survive, lose 1 bomb, and the enemy is repositioned;
  - if you have no bombs, the game ends (`GAME OVER`).

## Requirements
- Python 3.10+
- `pygame`

## Installation
```bash
pip install pygame
```

## Run the game
From the project root:
```bash
python -m project.launcher
```

Alternative:
```bash
python project/launcher.py
```

## Project structure
- `project/launcher.py` - entry point and menu loop.
- `project/start_menu.py` - start menu rendering and logic.
- `project/the_game.py` - main game loop.
- `project/movement.py` - keyboard input and wall-destruction logic.
- `project/update_game_state.py` - player state, bombs, teleport, win check.
- `project/shortest_path.py` - shortest pathfinding for the enemy (BFS).
- `project/draw.py` - maze, player, enemy, timer, and HUD rendering.
- `project/the_maze.py` - map definition.
- `project/empty_fields.py` - random empty-tile selection.
- `project/rules.py` - rules screen.
- `sound/` - audio files.

## Ideas for the next version
- Multiple levels with different difficulty.
- Score system and high score tracking.
- Pause/restart while in game.
- Best-time saving.
