from collections import Counter

class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        # Step 1: Check if a palindrome is even possible
        counts = Counter(s)
        odd_chars = [char for char, cnt in counts.items() if cnt % 2 != 0]
        
        if len(odd_chars) > 1:
            return ""
            
        mid_char = odd_chars[0] if odd_chars else ""
        
        # Step 2: Create our available pool for the first half of the palindrome
        half_counts = {char: cnt // 2 for char, cnt in counts.items()}
        
        best_candidate = ""
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        prefix = []
        
        half_length = len(s) // 2
        
        # Step 3: Greedy Prefix Matching for the first half
        for i in range(half_length):
            tgt_char = target[i]
            
            # Action A: DIVERGE (Find the smallest char > tgt_char to guarantee the string is greater)
            for char in alphabet:
                if char > tgt_char and half_counts.get(char, 0) > 0:
                    # Construct the first half candidate
                    rem_counts = dict(half_counts)
                    rem_counts[char] -= 1
                    
                    suffix = []
                    for c in alphabet:
                        if rem_counts.get(c, 0) > 0:
                            suffix.append(c * rem_counts[c])
                            
                    # Build full palindrome: prefix + diverge_char + sorted_remainder + mid + reversed_first_half
                    first_half = "".join(prefix) + char + "".join(suffix)
                    candidate = first_half + mid_char + first_half[::-1]
                    
                    if not best_candidate or candidate < best_candidate:
                        best_candidate = candidate
                        
                    break # We only need the smallest valid divergence character
                    
            # Action B: MATCH (Attempt to continue matching the target's prefix)
            if half_counts.get(tgt_char, 0) > 0:
                half_counts[tgt_char] -= 1
                prefix.append(tgt_char)
            else:
                # If we can't match the current character, we must stop evaluating this path
                break
        else:
            # Step 4: FULL MATCH (This 'else' triggers only if the loop didn't 'break')
            # We perfectly matched the target's first half. Now we check if the resulting palindrome is valid.
            first_half = "".join(prefix)
            candidate = first_half + mid_char + first_half[::-1]
            
            if candidate > target:
                if not best_candidate or candidate < best_candidate:
                    best_candidate = candidate
                    
        return best_candidate