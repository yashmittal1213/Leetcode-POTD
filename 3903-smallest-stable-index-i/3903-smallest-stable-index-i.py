class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        
        # min_suffix[i] stores min(nums[i..n-1])
        min_suffix = [0] * n
        min_suffix[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            min_suffix[i] = min(nums[i], min_suffix[i + 1])
        
        # Traverse from left to right tracking running maximum
        max_prefix = nums[0]
        for i in range(n):
            max_prefix = max(max_prefix, nums[i])
            if max_prefix - min_suffix[i] <= k:
                return i
                
        return -1