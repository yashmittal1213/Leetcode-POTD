class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Map each value to its current index in nums
        pos = {num: idx for idx, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            idx = pos[old_val]
            
            # Replace the element in the array
            nums[idx] = new_val
            
            # Update the index mapping
            pos[new_val] = idx
            del pos[old_val]
            
        return nums