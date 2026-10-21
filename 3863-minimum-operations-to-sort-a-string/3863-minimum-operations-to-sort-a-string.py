class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)
        sorted_s = "".join(sorted(s))

        # Already sorted
        if s == sorted_s:
            return 0

        # Impossible if length is 2 and not sorted
        if n == 2:
            return -1

        # Check if 1 operation is enough:
        # It's sufficient if either the first character or the last character
        # does not need to be moved to its position from across the whole array.
        first_diff = 0
        while s[first_diff] == sorted_s[first_diff]:
            first_diff += 1

        last_diff = n - 1
        while s[last_diff] == sorted_s[last_diff]:
            last_diff -= 1

        if first_diff > 0 or last_diff < n - 1:
            return 1

        # For 2 operations:
        # We need either min(s) to be available in s[:n-1]
        # OR max(s) to be available in s[1:]
        min_char = sorted_s[0]
        max_char = sorted_s[-1]

        if min_char in s[:-1] or max_char in s[1:]:
            return 2

        # Otherwise, min is strictly only at s[n-1] and max is strictly only at s[0]
        return 3