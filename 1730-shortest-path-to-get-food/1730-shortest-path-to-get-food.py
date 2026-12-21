from collections import deque

class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        start = None
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "*":
                    start = (r, c)
                    break
            if start is not None:
                break

        grid[start[0]][start[1]] = "X"
        
        queue = deque([(start[0], start[1], 0)])

        while queue:
            r, c, depth = queue.popleft()

            if r > 0:
                if grid[r-1][c] == "#":
                    return depth + 1
                elif grid[r-1][c] == "O":
                    grid[r-1][c] = "X"
                    queue.append([r - 1, c, depth + 1])

            if c > 0:
                if grid[r][c-1] == "#":
                    return depth + 1
                elif grid[r][c-1] == "O":
                    grid[r][c-1] = "X"
                    queue.append([r, c - 1, depth + 1])
            
            if r < len(grid) - 1:
                if grid[r+1][c] == "#":
                    return depth + 1
                elif grid[r+1][c] == "O":
                    grid[r+1][c] = "X"
                    queue.append([r + 1, c, depth + 1])
            
            if c < len(grid[0]) - 1:
                if grid[r][c+1] == "#":
                    return depth + 1
                elif grid[r][c+1] == "O":
                    grid[r][c+1] = "X"
                    queue.append([r, c + 1, depth + 1])
            
        return -1