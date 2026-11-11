class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        common = min(need1, need2)
        
        # 1. Buy each item type individually
        option1 = need1 * cost1 + need2 * cost2
        
        # 2. Buy type 3 items to cover all of need1 and need2
        option2 = max(need1, need2) * costBoth
        
        # 3. Buy type 3 items for the common amount, and individual items for the remainder
        option3 = common * costBoth + (need1 - common) * cost1 + (need2 - common) * cost2
        
        return min(option1, option2, option3)