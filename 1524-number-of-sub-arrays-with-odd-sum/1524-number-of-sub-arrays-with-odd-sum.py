class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        odd = even = ans = 0
        for x in arr:
            odd, even = (even + 1, odd) if x % 2 else (odd, even + 1)
            ans = (ans + odd) % (10**9 + 7)
        return ans