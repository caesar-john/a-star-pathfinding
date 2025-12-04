# A* Pathfinding Visualization

A visual implementation of the A* pathfinding algorithm using Python and Pygame.

## Prerequisites

- Python 3.6 or higher
- Pygame library


## Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install pygame directly:
   ```bash
   pip install pygame
   ```

## How to Run

Simply run the main script:
```bash
python main.py
```

## How to Use

### Setting Up the Grid

1. **Set Start Node (Green)**:
   - Press `S` key
   - Click on any empty cell to place the start node

2. **Set Goal Node (Red)**:
   - Press `G` key
   - Click on any empty cell to place the goal node

3. **Draw Obstacles (Black)**:
   - Left-click and drag to create obstacles/walls
   - You can also click individual cells

4. **Remove Nodes**:
   - Right-click on any node to remove it

### Running the Algorithm

- Press `SPACE` to start the pathfinding algorithm
- The algorithm will:
  - Show yellow nodes = open set (nodes being evaluated)
  - Show blue nodes = closed set (nodes already evaluated)
  - Show purple nodes = final path from start to goal

### Reset

- Press `R` key to reset the entire grid (clears start, goal, obstacles, and path)

## Controls Summary

| Key/Button | Action |
|------------|--------|
| `S` | Set Start node mode |
| `G` | Set Goal node mode |
| `SPACE` | Run A* algorithm |
| `R` | Reset grid |
| Left Click | Draw obstacles |
| Right Click | Remove nodes |

## Colors

- 🟢 **Green** - Start node
- 🔴 **Red** - Goal node
- ⬛ **Black** - Obstacles/Walls
- 🟡 **Yellow** - Open set (nodes to explore)
- 🔵 **Blue** - Closed set (nodes already explored)
- 🟣 **Purple** - Final path

