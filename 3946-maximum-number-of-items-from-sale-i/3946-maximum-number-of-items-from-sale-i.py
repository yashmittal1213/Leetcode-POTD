from collections import Counter
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        max_factor = max(f for f, _ in items)
        
        # Count frequency of each factor to quickly find multiples
        factor_counts = Counter(f for f, _ in items)
        
        # Precompute how many items have a factor divisible by each f
        multiples_count = [0] * (max_factor + 1)
        for f in range(1, max_factor + 1):
            if factor_counts[f] > 0:
                for multiple in range(f, max_factor + 1, f):
                    multiples_count[f] += factor_counts[multiple]
        
        # 0/1 Knapsack: dp[c] = max items from buying at most 1 copy of a subset with cost c
        dp = [-1] * (budget + 1)
        dp[0] = 0
        min_price = float('inf')
        
        for f, p in items:
            if p < min_price:
                min_price = p
            
            # Value of buying the first copy: 1 (itself) + free copies (excluding itself)
            val = multiples_count[f] 
            
            for c in range(budget, p - 1, -1):
                if dp[c - p] != -1:
                    if dp[c - p] + val > dp[c]:
                        dp[c] = dp[c - p] + val
                        
        # Spend any remaining budget on the cheapest available item
        ans = 0
        for c in range(budget + 1):
            if dp[c] != -1:
                extra_copies = (budget - c) // min_price
                ans = max(ans, dp[c] + extra_copies)
                
        return ans