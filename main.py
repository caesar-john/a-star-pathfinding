import pygame
import math
from queue import PriorityQueue

pygame.init()

WIDTH = 600
ROWS = 30
WIN = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("A* Pathfinding Visualization")

# Colors
RED = (255, 0, 0)        # Goal
GREEN = (0, 255, 0)      # Start
BLUE = (0, 120, 255)     # Closed set
YELLOW = (255, 255, 0)   # Open set
WHITE = (255, 255, 255)  # Empty
BLACK = (0, 0, 0)        # Obstacle
PURPLE = (128, 0, 128)   # Path
GREY = (80, 80, 80)      # Grid lines

class Node:
    def __init__(self, row, col, width, total_rows):
        self.row = row
        self.col = col
        self.x = col * width
        self.y = row * width
        self.color = WHITE
        self.neighbors = []
        self.width = width
        self.total_rows = total_rows

    def get_pos(self):
        return self.row, self.col

    def is_closed(self):
        return self.color == BLUE

    def is_open(self):
        return self.color == YELLOW

    def is_obstacle(self):
        return self.color == BLACK

    def is_start(self):
        return self.color == GREEN

    def is_goal(self):
        return self.color == RED

    def reset(self):
        self.color = WHITE

    def make_start(self):
        self.color = GREEN

    def make_closed(self):
        self.color = BLUE

    def make_open(self):
        self.color = YELLOW

    def make_obstacle(self):
        self.color = BLACK

    def make_goal(self):
        self.color = RED

    def make_path(self):
        self.color = PURPLE

    def draw(self, win):
        pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))

    def update_neighbors(self, grid):
        self.neighbors = []
        # DOWN
        if self.row < self.total_rows - 1 and not grid[self.row + 1][self.col].is_obstacle():
            self.neighbors.append(grid[self.row + 1][self.col])

        # UP
        if self.row > 0 and not grid[self.row - 1][self.col].is_obstacle():
            self.neighbors.append(grid[self.row - 1][self.col])

        # RIGHT
        if self.col < self.total_rows - 1 and not grid[self.row][self.col + 1].is_obstacle():
            self.neighbors.append(grid[self.row][self.col + 1])

        # LEFT
        if self.col > 0 and not grid[self.row][self.col - 1].is_obstacle():
            self.neighbors.append(grid[self.row][self.col - 1])

    def __lt__(self, other):
        return False

def h(p1, p2):
    # Manhattan distance heuristic
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)

def reconstruct_path(came_from, current, draw):
    while current in came_from:
        current = came_from[current]
        if not current.is_start():
            current.make_path()
        draw()

def make_grid(rows, width):
    grid = []
    gap = width // rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            node = Node(i, j, gap, rows)
            grid[i].append(node)
    return grid

def draw_grid(win, rows, width):
    gap = width // rows
    for i in range(rows):
        pygame.draw.line(win, GREY, (0, i * gap), (width, i * gap))
        for j in range(rows):
            pygame.draw.line(win, GREY, (j * gap, 0), (j * gap, width))

def draw(win, grid, rows, width):
    win.fill(WHITE)
    for row in grid:
        for node in row:
            node.draw(win)
    draw_grid(win, rows, width)
    pygame.display.update()

def get_clicked_pos(pos, rows, width):
    gap = width // rows
    x, y = pos
    row = y // gap
    col = x // gap
    return row, col

def a_star(draw, grid, start, goal):
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))
    came_from = {}

    g_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0
    f_score = {node: float("inf") for row in grid for node in row}
    f_score[start] = h(start.get_pos(), goal.get_pos())

    open_set_hash = {start}

    while not open_set.empty():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        current = open_set.get()[2]
        open_set_hash.remove(current)

        if current == goal:
            reconstruct_path(came_from, goal, draw)
            goal.make_goal()
            start.make_start()
            return True

        for neighbor in current.neighbors:
            tentative_g_score = g_score[current] + 1

            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + h(neighbor.get_pos(), goal.get_pos())
                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_open()

        draw()

        if current != start:
            current.make_closed()

    return False

def reset_grid(grid):
    for row in grid:
        for node in row:
            node.reset()

def main(win, width):
    grid = make_grid(ROWS, width)
    start = None
    goal = None
    run = True
    started = False
    setting_node = None # None/'start'/'goal'

    clock = pygame.time.Clock()

    while run:
        clock.tick(60)
        draw(win, grid, ROWS, width)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if started:
                continue

            if pygame.mouse.get_pressed()[0]:  # LEFT
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_pos(pos, ROWS, width)
                if row >= ROWS or col >= ROWS:
                    continue
                node = grid[row][col]
                if not node.is_start() and not node.is_goal():
                    node.make_obstacle()

            elif pygame.mouse.get_pressed()[2]:  # RIGHT
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_pos(pos, ROWS, width)
                if row >= ROWS or col >= ROWS:
                    continue
                node = grid[row][col]
                if node.is_start():
                    start = None
                if node.is_goal():
                    goal = None
                node.reset()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    setting_node = 'start'
                elif event.key == pygame.K_g:
                    setting_node = 'goal'
                elif event.key == pygame.K_r:
                    start = None
                    goal = None
                    reset_grid(grid)
                elif event.key == pygame.K_SPACE and start and goal:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    started = True
                    a_star(lambda: draw(win, grid, ROWS, width), grid, start, goal)
                    started = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if setting_node is not None:
                    pos = pygame.mouse.get_pos()
                    row, col = get_clicked_pos(pos, ROWS, width)
                    if row < ROWS and col < ROWS:
                        node = grid[row][col]
                        if setting_node == 'start' and not node.is_goal() and not node.is_obstacle():
                            if start:
                                start.reset()
                            start = node
                            node.make_start()
                        elif setting_node == 'goal' and not node.is_start() and not node.is_obstacle():
                            if goal:
                                goal.reset()
                            goal = node
                            node.make_goal()
                    setting_node = None

    pygame.quit()

if __name__ == "__main__":
    main(WIN, WIDTH)
    
