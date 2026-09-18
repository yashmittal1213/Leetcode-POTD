class Solution:
    def maxNumOfSubstrings(self, s: str) -> list[str]:
        # Step 1: Find first and last occurrences of each character
        first = {}
        last = {}
        for i, ch in enumerate(s):
            if ch not in first:
                first[ch] = i
            last[ch] = i

        # Step 2: Find all valid minimal intervals
        intervals = []
        for ch in first:
            left = first[ch]
            right = last[ch]
            is_valid = True

            i = left
            while i <= right:
                curr_ch = s[i]
                # If a character's first appearance is before 'left',
                # no valid substring can start at 'left'
                if first[curr_ch] < left:
                    is_valid = False
                    break
                right = max(right, last[curr_ch])
                i += 1

            if is_valid:
                intervals.append((left, right))

        # Step 3: Greedy selection sorted by end position
        intervals.sort(key=lambda x: x[1])

        ans = []
        prev_end = -1
        for l, r in intervals:
            if l > prev_end:
                ans.append(s[l : r + 1])
                prev_end = r

        return ans