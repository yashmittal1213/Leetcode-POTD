class Solution:
    def uniquePaths(self, grid: list[list[int]]) -> int:
        MOD = 1_000_000_007
        m, n = len(grid), len(grid[0])

        # dp[j] holds [out_down, out_right] entering from row above / left column
        # out_down: paths heading downwards into the next row
        # out_right: paths heading rightwards into the next column
        dp = [[0, 0] for _ in range(n + 1)]
        
        # Base case: at (0, 0), which is guaranteed to be empty (0)
        # It sends 1 path down and 1 path right
        dp[1] = [1, 1]

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue

                in_down = dp[c + 1][0]   # Arriving from cell (r - 1, c) moving downwards
                in_right = dp[c][1]      # Arriving from cell (r, c - 1) moving rightwards

                if grid[r][c] == 1:
                    # Mirror: swap directions
                    # down entry deflects right, right entry deflects down
                    dp[c + 1] = [in_right, in_down]
                else:
                    # Empty cell: sum all incoming paths and branch both ways
                    total = (in_down + in_right) % MOD
                    dp[c + 1] = [total, total]

        # Target cell (m - 1, n - 1) is empty; the answer is total arrivals
        return dp[n][0]