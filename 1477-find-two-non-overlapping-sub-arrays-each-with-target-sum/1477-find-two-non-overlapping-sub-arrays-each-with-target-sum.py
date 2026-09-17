class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        n = len(arr)
        min_len = [float('inf')] * n
        
        prefix_map = {0: -1}
        curr_sum = 0
        ans = float('inf')
        best_so_far = float('inf')
        
        for r in range(n):
            curr_sum += arr[r]
            
            # Check if a sub-array ending at index 'r' sums to 'target'
            if curr_sum - target in prefix_map:
                l = prefix_map[curr_sum - target]
                length = r - l
                
                # If there is a valid non-overlapping sub-array before index 'l + 1'
                if l >= 0 and min_len[l] != float('inf'):
                    ans = min(ans, length + min_len[l])
                
                best_so_far = min(best_so_far, length)
            
            # Update the minimum length sub-array seen up to index 'r'
            min_len[r] = best_so_far
            prefix_map[curr_sum] = r
            
        return ans if ans != float('inf') else -1