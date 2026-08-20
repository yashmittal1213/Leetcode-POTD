from typing import List

class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        # Initialize the two arrays with the first two elements
        arr1 = [nums[0]]
        arr2 = [nums[1]]
        
        # Iterate through the rest of the array
        for i in range(2, len(nums)):
            # Compare the last elements of both arrays
            if arr1[-1] > arr2[-1]:
                arr1.append(nums[i])
            else:
                arr2.append(nums[i])
                
        # Return the concatenated result
        return arr1 + arr2