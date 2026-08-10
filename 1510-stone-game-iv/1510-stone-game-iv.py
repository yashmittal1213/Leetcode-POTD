class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        # dp[i] will be True if the current player can win with i stones remaining
        dp = [False] * (n + 1)
        
        # Build the results from 1 to n
        for i in range(1, n + 1):
            # Check all possible perfect square moves
            # We use int(i**0.5) to get the largest integer k such that k*k <= i
            for k in range(1, int(i**0.5) + 1):
                # If we can reach a state where the opponent loses, we win!
                if not dp[i - k * k]:
                    dp[i] = True
                    break  # No need to check other moves, we found a winning strategy
                    
        return dp[n]