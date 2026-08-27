from collections import Counter

class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        # Frequency map of available characters
        counts = Counter(s)
        
        best_candidate = ""
        prefix = []
        
        # Alphabet string for fast O(1) ordered lookups
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        
        for i in range(len(target)):
            tgt_char = target[i]
            
            # 1. DIVERGE: Try to form a valid permutation by picking the smallest available char > tgt_char
            next_char = None
            for char in alphabet:
                if char > tgt_char and counts[char] > 0:
                    next_char = char
                    break
                    
            if next_char:
                # We found a valid divergence point. Construct the full candidate string.
                rem_counts = counts.copy()
                rem_counts[next_char] -= 1
                
                suffix = []
                for char in alphabet:
                    if rem_counts[char] > 0:
                        suffix.append(char * rem_counts[char])
                        
                candidate = "".join(prefix) + next_char + "".join(suffix)
                
                # Keep track of the lexicographically smallest candidate found so far
                if not best_candidate or candidate < best_candidate:
                    best_candidate = candidate
                    
            # 2. MATCH: Attempt to continue exactly matching the target's prefix
            if counts[tgt_char] > 0:
                counts[tgt_char] -= 1
                prefix.append(tgt_char)
            else:
                # If we cannot match the target's prefix character, no further evaluation is possible
                break
                
        return best_candidate