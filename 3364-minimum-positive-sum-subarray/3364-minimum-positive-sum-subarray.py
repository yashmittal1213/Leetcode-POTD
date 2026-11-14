class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        ans = float('inf')
        for i in range(len(nums)):
            s = 0
            for j in range(i, min(i+r, len(nums))):
                s += nums[j]
                if j-i+1 >= l and s > 0:
                    ans = min(ans, s)
        return ans if ans != float('inf') else -1