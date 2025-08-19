# Simulate a snake in a grid based on directions. Snake grows when it eats food,
# dies when it hits walls or itself. Return final body coordinates or "Game Over".
#
# Example:
# grid = (5,5), start = (2,2),
# directions = ['U','U','R','D','D','L','L','U'],
# food = {(1,2), (2,3)}
# Expected Output: [(2,3), (2,2), (1,2)] or 'Game Over'

from collections import deque

def simulate_snake(grid, start, directions, food):
    rows, cols = grid
    snake = deque([start])  # snake body
    body_set = {start}      # for quick collision check

    moves = {"U": (-1,0), "D": (1,0), "L": (0,-1), "R": (0,1)}

    for d in directions:
        head = snake[0]
        dx, dy = moves[d]
        new_head = (head[0] + dx, head[1] + dy)

        # check wall hit
        if not (0 <= new_head[0] < rows and 0 <= new_head[1] < cols):
            return "Game Over"

        # check self collision
        if new_head in body_set and new_head != snake[-1]:
            return "Game Over"

        # move snake
        snake.appendleft(new_head)
        body_set.add(new_head)

        if new_head in food:
            food.remove(new_head)  # grow (don't pop tail)
        else:
            tail = snake.pop()
            body_set.remove(tail)

    return list(snake)

# Example usage:
print(simulate_snake((5,5), (2,2), ['U','U','R','D','D','L','L','U'], {(1,2),(2,3)}))
# Output: [(2,3), (2,2), (1,2)]  or 'Game Over'
