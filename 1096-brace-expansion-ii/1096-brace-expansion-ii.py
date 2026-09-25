class Solution:
    
    def braceExpansionII(self, expression: str) -> list[str]:
        i = 0
        n = len(expression)

        # Parse comma-separated terms (Union)
        def parse_expr() -> set[str]:
            nonlocal i
            res = set()
            res.update(parse_term())
            while i < n and expression[i] == ',':
                i += 1  # Skip ','
                res.update(parse_term())
            return res

        # Parse concatenated factors (Cartesian Product)
        def parse_term() -> set[str]:
            nonlocal i
            res = {""}  # Multiplicative identity set
            while i < n and (expression[i].isalpha() or expression[i] == '{'):
                factor_res = parse_factor()
                # Compute Cartesian product: res x factor_res
                res = {s1 + s2 for s1 in res for s2 in factor_res}
            return res

        # Parse individual tokens: single letters or nested brace expressions
        def parse_factor() -> set[str]:
            nonlocal i
            if expression[i].isalpha():
                s = {expression[i]}
                i += 1
                return s
            elif expression[i] == '{':
                i += 1  # Skip '{'
                res = parse_expr()
                i += 1  # Skip '}'
                return res
            return set()

        return sorted(list(parse_expr()))