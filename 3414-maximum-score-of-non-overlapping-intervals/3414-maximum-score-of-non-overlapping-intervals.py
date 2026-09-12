from bisect import bisect_right
from typing import List

class Solution:
    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        
        # Store intervals with original indices and sort by left boundary
        sorted_intervals = []
        for i, (l, r, w) in enumerate(intervals):
            sorted_intervals.append((l, r, w, i))
            
        sorted_intervals.sort(key=lambda x: x[0])
        
        # Extract left endpoints for binary search
        starts = [x[0] for x in sorted_intervals]
        
        # Precompute the next non-overlapping interval index for each interval
        nxt = [0] * n
        for i in range(n):
            r = sorted_intervals[i][1]
            # bisect_right finds the first index with start > r
            nxt[i] = bisect_right(starts, r)
            
        # dp[i][c] stores (max_weight, sorted_index_list)
        # choosing at most c non-overlapping intervals from sorted_intervals[i:]
        dp = [[(0, []) for _ in range(5)] for _ in range(n + 1)]
        
        for i in range(n - 1, -1, -1):
            l_i, r_i, w_i, id_i = sorted_intervals[i]
            nxt_idx = nxt[i]
            
            for c in range(1, 5):
                # Option 1: Skip interval i
                w1, list1 = dp[i + 1][c]
                
                # Option 2: Take interval i
                w_next, list_next = dp[nxt_idx][c - 1]
                w2 = w_i + w_next
                list2 = sorted(list_next + [id_i])
                
                # Decision step: Maximize weight, then minimize index list lexicographically
                if w2 > w1:
                    dp[i][c] = (w2, list2)
                elif w1 > w2:
                    dp[i][c] = (w1, list1)
                else:
                    if list2 < list1:
                        dp[i][c] = (w2, list2)
                    else:
                        dp[i][c] = (w1, list1)
                        
        return dp[0][4][1]