from typing import List

class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n = len(nums)
        # 1. Pair each number with its original index and sort them by value
        sorted_nums = sorted([(nums[i], i) for i in range(n)])
        
        res = [0] * n
        i = 0
        
        # 2. Iterate to find connected components based on the limit
        while i < n:
            j = i + 1
            # Expand the current component as long as the adjacent difference is <= limit
            while j < n and sorted_nums[j][0] - sorted_nums[j - 1][0] <= limit:
                j += 1
            
            # 3. For the identified component block [i:j], extract and sort the original indices
            # The values are already sorted because we are iterating over sorted_nums
            component_indices = sorted([idx for val, idx in sorted_nums[i:j]])
            
            # Place the sorted values into the sorted original indices
            for k in range(j - i):
                res[component_indices[k]] = sorted_nums[i + k][0]
                
            # Jump to the start of the next component
            i = j
            
        return res