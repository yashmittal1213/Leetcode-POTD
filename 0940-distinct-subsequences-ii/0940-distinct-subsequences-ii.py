class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        # Stores count of distinct subsequences ending at each character ('a'..'z')
        last = [0] * 26
        
        for char in s:
            idx = ord(char) - ord('a')
            # Append current char to all previous subsequences, plus 1 for char itself
            last[idx] = (sum(last) + 1) % MOD
            
        return sum(last) % MOD