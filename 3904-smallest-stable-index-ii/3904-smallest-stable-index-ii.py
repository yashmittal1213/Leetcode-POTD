class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        
        # Build suffix minimums array
        suff_min = [0] * n
        suff_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suff_min[i] = min(nums[i], suff_min[i + 1])
            
        curr_max = 0
        # Iterate forward to find the smallest stable index
        for i in range(n):
            curr_max = max(curr_max, nums[i])
            if curr_max - suff_min[i] <= k:
                return i
                
        return -1