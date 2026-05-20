import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 300
SCREEN_HEIGHT = 600
BLOCK_SIZE = 30

GRID_WIDTH = SCREEN_WIDTH // BLOCK_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // BLOCK_SIZE

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GRAY = (40, 40, 40)
WHITE = (255, 255, 255)

COLORS = [
    (0, 255, 255),
    (255, 255, 0),
    (128, 0, 128),
    (0, 255, 0),
    (255, 0, 0),
    (0, 0, 255),
    (255, 165, 0),
]

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],

    [[1, 1],
     [1, 1]],

    [[0, 1, 0],
     [1, 1, 1]],

    [[0, 1, 1],
     [1, 1, 0]],

    [[1, 1, 0],
     [0, 1, 1]],

    [[1, 0, 0],
     [1, 1, 1]],

    [[0, 0, 1],
     [1, 1, 1]],
]

# Create grid
grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

class Piece:
    def __init__(self):
        self.shape = random.choice(SHAPES)
        self.color = random.choice(COLORS)
        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

current_piece = Piece()

# Draw grid
def draw_grid():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            pygame.draw.rect(
                screen,
                grid[y][x],
                (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            )

            pygame.draw.rect(
                screen,
                GRAY,
                (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE),
                1
            )

# Draw current piece
def draw_piece(piece):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                pygame.draw.rect(
                    screen,
                    piece.color,
                    (
                        (piece.x + x) * BLOCK_SIZE,
                        (piece.y + y) * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                )

# Check collision
def valid_move(piece, dx, dy):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                new_x = piece.x + x + dx
                new_y = piece.y + y + dy

                if (
                    new_x < 0 or
                    new_x >= GRID_WIDTH or
                    new_y >= GRID_HEIGHT
                ):
                    return False

                if new_y >= 0 and grid[new_y][new_x] != BLACK:
                    return False

    return True

# Lock piece into grid
def lock_piece(piece):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                grid[piece.y + y][piece.x + x] = piece.color

# Clear full lines
def clear_lines():
    global grid

    new_grid = [row for row in grid if BLACK in row]
    lines_cleared = GRID_HEIGHT - len(new_grid)

    for _ in range(lines_cleared):
        new_grid.insert(0, [BLACK for _ in range(GRID_WIDTH)])

    grid = new_grid

# Game loop
fall_time = 0
fall_speed = 500

running = True

while running:
    screen.fill(BLACK)

    fall_time += clock.get_rawtime()
    clock.tick()

    # Auto fall
    if fall_time > fall_speed:
        fall_time = 0

        if valid_move(current_piece, 0, 1):
            current_piece.y += 1
        else:
            lock_piece(current_piece)
            clear_lines()
            current_piece = Piece()

            # Game over
            if not valid_move(current_piece, 0, 0):
                running = False

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                if valid_move(current_piece, -1, 0):
                    current_piece.x -= 1

            if event.key == pygame.K_RIGHT:
                if valid_move(current_piece, 1, 0):
                    current_piece.x += 1

            if event.key == pygame.K_DOWN:
                if valid_move(current_piece, 0, 1):
                    current_piece.y += 1

            if event.key == pygame.K_UP:
                old_shape = current_piece.shape
                current_piece.rotate()

                if not valid_move(current_piece, 0, 0):
                    current_piece.shape = old_shape

    draw_grid()
    draw_piece(current_piece)

    pygame.display.update()

pygame.quit()