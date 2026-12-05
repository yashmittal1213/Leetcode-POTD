
class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                a = ord(stack[-1])
                b = ord(ch)

                if abs(a - b) == 1 or abs(a - b) == 25:
                    stack.pop()
                    continue

            stack.append(ch)

        return "".join(stack)
