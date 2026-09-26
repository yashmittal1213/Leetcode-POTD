class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        # Convert knowledge list into a hash map for O(1) lookups
        k_map = {key: val for key, val in knowledge}
        
        res = []
        key_buf = []
        in_bracket = False
        
        for char in s:
            if char == '(':
                in_bracket = True
            elif char == ')':
                in_bracket = False
                key = "".join(key_buf)
                res.append(k_map.get(key, "?"))
                key_buf.clear()
            elif in_bracket:
                key_buf.append(char)
            else:
                res.append(char)
                
        return "".join(res)