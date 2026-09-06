class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        if m < n:
            return 0
            
        # dp[j] stores the count of distinct subsequences matching t[:j]
        dp = [0] * (n + 1)
        dp[0] = 1  # Base case: empty string match
        
        for char_s in s:
            # Iterate backwards to maintain previous state values
            for j in range(n, 0, -1):
                if char_s == t[j - 1]:
                    dp[j] += dp[j - 1]
                    
        return dp[n]