class Solution:
    def countCommas(self, n: int) -> int:
        total_commas = 0
        threshold = 1000
        
        # Accumulate contribution from each comma threshold (10^3, 10^6, 10^9, ...)
        while threshold <= n:
            total_commas += (n - threshold + 1)
            threshold *= 1000
            
        return total_commas