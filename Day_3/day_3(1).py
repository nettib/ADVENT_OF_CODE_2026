with open("./test.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

def get_no_of_squares(grid: list[list[str]]) -> int:
    rows = len(grid)
    cols = len(grid[0])

    def inbound(r, c):
        return 0 <= r < rows and 0 <= c < cols

    trees = set()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                trees.add((r, c))

    squares = 0

    for r, c in trees:
        for d in range(1, min(rows, cols)):
            if not inbound(r + d, c + d):
                break

            if (r + d, c) in trees and (r, c + d) in trees and (r + d, c + d) in trees:
                squares += 1

    return squares


print(get_no_of_squares(grid))
