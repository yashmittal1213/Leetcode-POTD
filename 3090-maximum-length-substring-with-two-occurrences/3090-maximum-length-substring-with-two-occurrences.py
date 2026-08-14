class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        freq = {}
        left = 0
        max_len = 0
        
        for right in range(len(s)):
            # Add the current character to our window
            curr_char = s[right]
            freq[curr_char] = freq.get(curr_char, 0) + 1
            
            # If the character count exceeds 2, shrink the window from the left
            while freq[curr_char] > 2:
                left_char = s[left]
                freq[left_char] -= 1
                left += 1
                
            # Update the maximum valid window length found so far
            max_len = max(max_len, right - left + 1)
            
        return max_len