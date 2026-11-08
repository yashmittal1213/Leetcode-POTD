class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        r=[sum(x) for x in grid]
        c=[sum(x) for x in zip(*grid)]
        return sum(grid[i][j] for i in range(len(grid)) for j in range(len(grid[0])) if r[i]>1 or c[j]>1)