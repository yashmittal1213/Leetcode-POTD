from typing import List

class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        if not grid or not grid[0]:
            return 0
        
        m, n = len(grid), len(grid[0])
        valid_islands = 0
        
        for r in range(m):
            for c in range(n):
                # Found an unvisited land cell
                if grid[r][c] > 0:
                    island_sum = 0
                    stack = [(r, c)]
                    island_sum += grid[r][c]
                    grid[r][c] = 0  # Mark as visited by setting to 0
                    
                    # Iterative DFS to traverse the 4-directionally connected island
                    while stack:
                        curr_r, curr_c = stack.pop()
                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = curr_r + dr, curr_c + dc
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0:
                                island_sum += grid[nr][nc]
                                grid[nr][nc] = 0  # Mark as visited
                                stack.append((nr, nc))
                                
                    # Check if the total value of the island is divisible by k
                    if island_sum % k == 0:
                        valid_islands += 1
                        
        return valid_islands