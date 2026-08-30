from typing import List

class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        n = len(nums)
        
        # Find the indices of the minimum and maximum elements
        min_idx = nums.index(min(nums))
        max_idx = nums.index(max(nums))
        
        # Identify which index comes first and which comes second
        i = min(min_idx, max_idx)
        j = max(min_idx, max_idx)
        
        # Calculate the three possible deletion strategies
        both_from_front = j + 1
        both_from_back = n - i
        one_from_each_side = (i + 1) + (n - j)
        
        # Return the most optimal strategy
        return min(both_from_front, both_from_back, one_from_each_side)