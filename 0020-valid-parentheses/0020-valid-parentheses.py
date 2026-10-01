class Solution:
    def isValid(self, s: str) -> bool:
        # Map each closing bracket to its corresponding opening bracket
        bracket_map = {")": "(", "}": "{", "]": "["}
        stack = []

        for char in s:
            if char in bracket_map:
                # If stack is not empty, pop the top element; otherwise use a dummy value
                top_element = stack.pop() if stack else '#'
                
                # Check if the popped bracket matches the expected opening bracket
                if bracket_map[char] != top_element:
                    return False
            else:
                # It's an opening bracket, push onto the stack
                stack.append(char)

        # Valid only if no unmatched opening brackets remain
        return not stack