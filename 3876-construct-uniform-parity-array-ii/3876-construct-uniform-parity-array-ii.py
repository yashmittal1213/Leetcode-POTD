class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        # 1. All elements are even -> All Even is possible
        # 2. Minimum element is odd -> All Odd is possible
        return min(nums1) % 2 != 0 or all(x % 2 == 0 for x in nums1)