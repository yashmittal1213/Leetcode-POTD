from typing import List

class Solution:
    def stoneGameV(self, stoneValue: List[int]) -> int:
        n = len(stoneValue)
        
        # Base case: only one stone left, the game ends
        if n == 1:
            return 0
            
        # Prefix sums for O(1) subarray sum queries
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + stoneValue[i]
            
        # dp[i][j] stores the max score for subarray stoneValue[i...j]
        dp = [[0] * n for _ in range(n)]
        
        # max_l[i][j] stores max(dp[i][k] + sum(i...k)) for k in range i to j
        max_l = [[0] * n for _ in range(n)]
        
        # max_r[i][j] stores max(dp[k][j] + sum(k...j)) for k in range i to j
        max_r = [[0] * n for _ in range(n)]
        
        # Initialize base states for subarrays of length 1
        for i in range(n):
            max_l[i][i] = stoneValue[i]
            max_r[i][i] = stoneValue[i]
            
        # Bottom-up DP: i goes backwards, j goes forwards
        for i in range(n - 1, -1, -1):
            mid = i  # Two-pointer crossover tracker
            
            for j in range(i + 1, n):
                total_sum = pref[j + 1] - pref[i]
                
                # Advance 'mid' while the left sum is strictly less than the right sum
                while mid < j and (pref[mid + 1] - pref[i]) * 2 < total_sum:
                    mid += 1
                    
                res = 0
                
                # Choices where Left Sum < Right Sum (Alice plays on the left side)
                if mid > i:
                    res = max(res, max_l[i][mid - 1])
                    
                # Choices where Left Sum >= Right Sum
                if mid < j:
                    if (pref[mid + 1] - pref[i]) * 2 == total_sum:
                        # Tie: Alice can choose the best from either side
                        res = max(res, max_l[i][mid], max_r[mid + 1][j])
                    else:
                        # Left Sum > Right Sum (Alice plays on the right side)
                        res = max(res, max_r[mid + 1][j])
                        
                dp[i][j] = res
                
                # Update prefix and suffix max trackers for future O(1) lookups
                max_l[i][j] = max(max_l[i][j - 1], res + total_sum)
                max_r[i][j] = max(max_r[i + 1][j], res + total_sum)
                
        return dp[0][n - 1]