class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()

        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        nums = sorted(digits, reverse=True)

        if len(nums) < 2:
            return -1

        return nums[1]
        