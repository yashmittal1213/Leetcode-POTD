from typing import List
from functools import lru_cache

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        
        # Precompute suffix sums to quickly get total remaining stones
        suffix_sum = [0] * n
        suffix_sum[-1] = piles[-1]
        for i in range(n - 2, -1, -1):
            suffix_sum[i] = suffix_sum[i + 1] + piles[i]
            
        # dp(i, M) returns the max stones the current player can get starting at index i
        @lru_cache(None)
        def dp(i, m):
            # Base case: If we can take all remaining piles, take them all
            if i + 2 * m >= n:
                return suffix_sum[i]
            
            # Try all valid moves X from 1 to 2M
            min_opponent_score = float('inf')
            for x in range(1, 2 * m + 1):
                # We want to minimize the stones the opponent can collect from the remaining piles
                opponent_score = dp(i + x, max(m, x))
                min_opponent_score = min(min_opponent_score, opponent_score)
                
            # Our score is the total available stones minus the opponent's best possible score
            return suffix_sum[i] - min_opponent_score
            
        # Alice starts at index 0 with M = 1
        return dp(0, 1)