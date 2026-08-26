class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        left = 0
        count = 0
        best_str = ""
        
        for right, char in enumerate(s):
            if char == '1':
                count += 1
                
            # Aggressively trim leading zeros to keep the window as short as possible
            while left <= right and s[left] == '0':
                left += 1
                
            # If we have too many 1s, shrink from the left until we are back to k
            while count > k:
                if s[left] == '1':
                    count -= 1
                left += 1
                
                # Trim leading zeros again after dropping the leftmost '1'
                while left <= right and s[left] == '0':
                    left += 1
                    
            # Evaluate the current valid window
            if count == k:
                curr_str = s[left:right + 1]
                
                if not best_str:
                    best_str = curr_str
                elif len(curr_str) < len(best_str):
                    best_str = curr_str
                elif len(curr_str) == len(best_str) and curr_str < best_str:
                    best_str = curr_str
                    
        return best_str