
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted([s.count(ch) for ch in set(s)], reverse=True)

        return sum(freq[k:])