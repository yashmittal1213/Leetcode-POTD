class Solution:
    def smallestIndex(self, nums: list[int]) -> int:
        for i, num in enumerate(nums):
            # Calculate the sum of digits of nums[i]
            digit_sum = sum(int(digit) for digit in str(num))
            
            # Return the first (smallest) index that matches
            if digit_sum == i:
                return i
                
        return -1