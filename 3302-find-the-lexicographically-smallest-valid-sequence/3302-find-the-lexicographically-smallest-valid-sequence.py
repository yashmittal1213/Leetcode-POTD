class Solution:
    def validSequence(self, word1: str, word2: str) -> list[int]:
        n, m = len(word1), len(word2)
        
        # last_match[j] stores the largest index in word1 that matches word2[j]
        # and satisfies the valid sequence criteria for the suffix word2[j:]
        last_match = [-1] * m
        
        i, j = n - 1, m - 1
        while i >= 0 and j >= 0:
            if word1[i] == word2[j]:
                last_match[j] = i
                j -= 1
            i -= 1
            
        ans = []
        can_skip = True
        j = 0
        
        # Greedily match from left to right
        for i in range(n):
            if j == m:
                break
                
            if word1[i] == word2[j]:
                ans.append(i)
                j += 1
            elif can_skip and (j == m - 1 or i < last_match[j + 1]):
                can_skip = False  # Use our one-time change/skip privilege
                ans.append(i)
                j += 1
                
        return ans if len(ans) == m else []