from collections import deque

class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        start = None
        rows, cols = len(grid), len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "*":
                    start = (r, c)
                    break
            if start is not None:
                break

        grid[start[0]][start[1]] = "X"
        
        queue = deque([(start[0], start[1], 0)])

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        while queue:
            r, c, depth = queue.popleft()

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                
                if grid[nr][nc] == "#":
                    return depth + 1
                
                if grid[nr][nc] == "O":
                    grid[nr][nc] = "X"
                    queue.append((nr, nc, depth + 1))
            
        return -1