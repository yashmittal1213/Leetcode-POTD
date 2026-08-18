class Solution:
    def largestInteger(self, nums: list[int], k: int) -> int:
        from collections import defaultdict

        subarray_count = defaultdict(int)
        n = len(nums)

        # Count in how many distinct subarrays of size k each number appears
        for i in range(n - k + 1):
            sub = set(nums[i : i + k])
            for num in sub:
                subarray_count[num] += 1

        # Find the largest integer that appears in exactly one subarray
        ans = -1
        for num, count in subarray_count.items():
            if count == 1:
                ans = max(ans, num)

        return ans