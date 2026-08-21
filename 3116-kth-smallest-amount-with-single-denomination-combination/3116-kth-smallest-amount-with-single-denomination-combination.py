from typing import List
import math

class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:
        n = len(coins)
        subsets = []
        
        # Precompute the LCM and the Inclusion-Exclusion sign for all 2^N - 1 subsets
        for mask in range(1, 1 << n):
            current_lcm = 1
            set_bits = 0
            
            for i in range(n):
                if mask & (1 << i):
                    # Compute LCM using the GCD property to ensure compatibility
                    current_lcm = (current_lcm * coins[i]) // math.gcd(current_lcm, coins[i])
                    set_bits += 1
            
            # Odd sized subsets add to the total, even sized subsets subtract
            sign = 1 if set_bits % 2 == 1 else -1
            subsets.append((current_lcm, sign))
            
        def count_valid_amounts(x: int) -> int:
            total = 0
            for lcm_val, sign in subsets:
                total += sign * (x // lcm_val)
            return total

        # Binary Search bounds
        low = 1
        high = min(coins) * k
        
        while low < high:
            mid = (low + high) // 2
            
            # If the number of valid amounts <= mid is at least k, 
            # the answer could be mid or something smaller.
            if count_valid_amounts(mid) >= k:
                high = mid
            else:
                low = mid + 1
                
        return low