class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        
        def can_sort_with_k(k: int) -> bool:
            prev_max = float('-inf')
            
            for start in range(0, n, k):
                # Count the drops within the subarray including wrap-around
                drops = 0
                drop_idx = -1
                
                for i in range(k):
                    curr_val = nums[start + i]
                    next_val = nums[start + (i + 1) % k]
                    if curr_val > next_val:
                        drops += 1
                        drop_idx = i
                        if drops > 1:
                            return False
                
                # Determine min and max after rotation
                if drops == 0:
                    # All elements equal or non-decreasing with wrap-around
                    # (nums[start] == nums[start + 1] == ... == nums[start + k - 1])
                    sub_min = nums[start]
                    sub_max = nums[start + k - 1]
                else:
                    # Exactly 1 drop: rotated array starts at drop_idx + 1
                    sub_min = nums[start + (drop_idx + 1) % k]
                    sub_max = nums[start + drop_idx]
                
                # Check consistency with previous blocks
                if sub_min < prev_max:
                    return False
                
                prev_max = sub_max
                
            return True

        total_sum = 0
        # Iterate over all possible divisors k of n
        for k in range(1, n + 1):
            if n % k == 0:
                if can_sort_with_k(k):
                    total_sum += k
                    
        return total_sum