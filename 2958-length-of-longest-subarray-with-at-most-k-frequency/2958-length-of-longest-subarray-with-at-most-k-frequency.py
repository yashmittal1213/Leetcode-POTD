from typing import List
from collections import defaultdict

class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        freq = defaultdict(int)
        left = 0
        max_length = 0
        
        for right in range(len(nums)):
            # Add the current element to our window
            freq[nums[right]] += 1
            
            # If the current element's frequency exceeds k, shrink the window from the left
            while freq[nums[right]] > k:
                freq[nums[left]] -= 1
                left += 1
                
            # Update the maximum valid window length found so far
            max_length = max(max_length, right - left + 1)
            
        return max_length