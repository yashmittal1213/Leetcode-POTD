class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        # Square all elements and sort them in descending order
        squares = sorted([x * x for x in nums], reverse=True)
        
        n = len(squares)
        mid = (n + 1) // 2
        
        # The largest squares get positive signs, and the smallest get negative signs
        return sum(squares[:mid]) - sum(squares[mid:])