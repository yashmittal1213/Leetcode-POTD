
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs, reverse=True)

        a = nums[0]
        b = nums[1]

        return max(
            a * b * 100000,
            a * b * -100000,
            a * b * max(nums[2:])
        )
