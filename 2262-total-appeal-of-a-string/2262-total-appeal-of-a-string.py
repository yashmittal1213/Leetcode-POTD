
class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        appeal = 0

        for i, ch in enumerate(s):
            appeal += i - last.get(ch, -1)
            total += appeal
            last[ch] = i

        return total
