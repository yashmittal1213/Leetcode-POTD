class Solution:
    def hasValidPath(self, grid: list[list[str]]) -> bool:
        m, n = len(grid), len(grid[0])
        
        # 1. Any path from (0,0) to (m-1, n-1) has length (m + n - 1).
        # A valid parentheses string must have an even length.
        if (m + n - 1) % 2 != 0:
            return False
            
        # 2. Starting cell must be '(' and target cell must be ')'
        if grid[0][0] == ')' or grid[m - 1][n - 1] == '(':
            return False
            
        max_balance = (m + n - 1) // 2
        visited = set()
        
        def dfs(r: int, c: int, balance: int) -> bool:
            # If balance drops below 0 (invalid prefix) or exceeds remaining capacity
            if balance < 0 or balance > max_balance:
                return False
                
            # If bottom-right target cell is reached
            if r == m - 1 and c == n - 1:
                return balance == 0
                
            state = (r, c, balance)
            if state in visited:
                return False
            visited.add(state)
            
            # Explore DOWN and RIGHT movements
            for dr, dc in [(1, 0), (0, 1)]:
                nr, nc = r + dr, c + dc
                if nr < m and nc < n:
                    delta = 1 if grid[nr][nc] == '(' else -1
                    if dfs(nr, nc, balance + delta):
                        return True
                        
            return False

        # Initial call starting at (0, 0) with balance = 1 for grid[0][0] = '('
        return dfs(0, 0, 1)