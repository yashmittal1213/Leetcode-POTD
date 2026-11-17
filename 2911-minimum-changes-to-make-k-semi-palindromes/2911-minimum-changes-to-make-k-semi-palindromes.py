class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)
        cost = [[0] * n for _ in range(n)]

        for l in range(n):
            for r in range(l + 1, n):
                m = r - l + 1
                best = m

                for d in range(1, m):
                    if m % d == 0:
                        changes = 0

                        for i in range(d):
                            a = l + i
                            b = l + i + ((m - 1 - i) // d) * d

                            while a < b:
                                if s[a] != s[b]:
                                    changes += 1
                                a += d
                                b -= d

                        best = min(best, changes)

                cost[l][r] = best

        dp = [[float('inf')] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 0

        for i in range(1, n + 1):
            for j in range(1, k + 1):
                for p in range(i - 1):
                    if dp[p][j - 1] != float('inf'):
                        dp[i][j] = min(dp[i][j], dp[p][j - 1] + cost[p][i - 1])

        return dp[n][k]