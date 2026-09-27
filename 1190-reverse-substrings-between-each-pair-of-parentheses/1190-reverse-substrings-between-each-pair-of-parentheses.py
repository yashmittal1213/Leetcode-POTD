class Solution:
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        pair = [0] * n
        stack = []
        
        # Step 1: Pre-process matching parenthesis indices
        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            elif char == ')':
                j = stack.pop()
                pair[i] = j
                pair[j] = i
        
        # Step 2: Traverse and collect characters by toggling directions
        res = []
        i = 0
        step = 1
        
        while i < n:
            if s[i] in '()':
                i = pair[i]
                step = -step
            else:
                res.append(s[i])
            i += step
            
        return "".join(res)