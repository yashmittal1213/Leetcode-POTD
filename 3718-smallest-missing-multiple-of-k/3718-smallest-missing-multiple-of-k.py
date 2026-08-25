from typing import List

class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        # Convert the list to a set for O(1) lookups
        nums_set = set(nums)
        
        # Start with the first positive multiple of k
        current_multiple = k
        
        # Increment by k until we find a multiple not in the set
        while current_multiple in nums_set:
            current_multiple += k
            
        return current_multiple