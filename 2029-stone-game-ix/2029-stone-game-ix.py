from typing import List

class Solution:
    def stoneGameIX(self, stones: List[int]) -> bool:
        # Count the frequencies of the remainders when divided by 3
        counts = [0, 0, 0]
        for stone in stones:
            counts[stone % 3] += 1
            
        # Case 1: Even number of 0s (Turn-skips cancel out)
        if counts[0] % 2 == 0:
            # Alice wins if she has at least one '1' and at least one '2' to start the pattern
            return counts[1] > 0 and counts[2] > 0
            
        # Case 2: Odd number of 0s (Parity is flipped against Alice)
        else:
            # Alice wins only if there's a heavy imbalance allowing her to exhaust Bob's stones
            return abs(counts[1] - counts[2]) > 2