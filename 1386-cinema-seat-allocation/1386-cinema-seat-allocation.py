from typing import List
import collections

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: List[List[int]]) -> int:
        # Group reserved seats by row using bitmasks
        reserved_map = collections.defaultdict(int)
        
        for row, seat in reservedSeats:
            # Set the i-th bit to 1 if the seat is reserved
            reserved_map[row] |= (1 << seat)
            
        # Masks for the three valid 4-seat blocks
        # Left: seats 2, 3, 4, 5 
        left_mask = (1 << 2) | (1 << 3) | (1 << 4) | (1 << 5)       # 60
        # Right: seats 6, 7, 8, 9 
        right_mask = (1 << 6) | (1 << 7) | (1 << 8) | (1 << 9)      # 960
        # Middle: seats 4, 5, 6, 7 
        middle_mask = (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7)     # 240
        
        max_families = 0
        
        # Calculate families for rows with reservations
        for mask in reserved_map.values():
            left_free = (mask & left_mask) == 0
            right_free = (mask & right_mask) == 0
            middle_free = (mask & middle_mask) == 0
            
            if left_free and right_free:
                max_families += 2
            elif left_free or right_free or middle_free:
                max_families += 1
                
        # Calculate families for completely empty rows
        empty_rows = n - len(reserved_map)
        max_families += empty_rows * 2
        
        return max_families