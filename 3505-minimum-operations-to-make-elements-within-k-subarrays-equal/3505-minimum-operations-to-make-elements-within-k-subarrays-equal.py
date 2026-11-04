import heapq
from collections import defaultdict

class DualHeap:
    """Maintains median and absolute deviation sum over a sliding window."""
    def __init__(self, x: int):
        self.x = x
        self.k_small = (x + 1) // 2  # Max heap holds ceil(x / 2) elements
        self.k_large = x // 2        # Min heap holds floor(x / 2) elements
        self.small = []              # Max-heap (invert values)
        self.large = []              # Min-heap
        self.delayed = defaultdict(int)
        self.sum_small = 0
        self.sum_large = 0
        self.size_small = 0
        self.size_large = 0

    def _prune(self, heap, is_small):
        while heap:
            val = -heap[0] if is_small else heap[0]
            if self.delayed[val] > 0:
                self.delayed[val] -= 1
                heapq.heappop(heap)
            else:
                break

    def add(self, num: int):
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
            self.sum_small += num
            self.size_small += 1
        else:
            heapq.heappush(self.large, num)
            self.sum_large += num
            self.size_large += 1
        self._rebalance()

    def remove(self, num: int):
        self.delayed[num] += 1
        if self.small and num <= -self.small[0]:
            self.size_small -= 1
            self.sum_small -= num
            if num == -self.small[0]:
                self._prune(self.small, True)
        else:
            self.size_large -= 1
            self.sum_large -= num
            if self.large and num == self.large[0]:
                self._prune(self.large, False)
        self._rebalance()

    def _rebalance(self):
        while self.size_small > self.k_small:
            self._prune(self.small, True)
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
            self.sum_small -= val
            self.sum_large += val
            self.size_small -= 1
            self.size_large += 1

        while self.size_small < self.k_small and self.size_large > 0:
            self._prune(self.large, False)
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
            self.sum_large -= val
            self.sum_small += val
            self.size_large -= 1
            self.size_small += 1

        self._prune(self.small, True)
        self._prune(self.large, False)

    def get_cost(self) -> int:
        median = -self.small[0]
        # Sum of |val - median|:
        # (size_small * median - sum_small) + (sum_large - size_large * median)
        return (self.size_small * median - self.sum_small) + (self.sum_large - self.size_large * median)


class Solution:
    def minOperations(self, nums: list[int], x: int, k: int) -> int:
        n = len(nums)
        # cost[i] = operations to make nums[i-x : i] equal
        cost = [0] * (n + 1)
        
        dh = DualHeap(x)
        for i in range(n):
            dh.add(nums[i])
            if i >= x:
                dh.remove(nums[i - x])
            if i >= x - 1:
                cost[i + 1] = dh.get_cost()

        # DP: dp[j][i] = min cost to select j non-overlapping subarrays of size x from nums[:i]
        INF = float('inf')
        dp = [0] * (n + 1)

        for j in range(1, k + 1):
            next_dp = [INF] * (n + 1)
            for i in range(j * x, n + 1):
                # Either skip index i or take the window ending at i
                next_dp[i] = min(next_dp[i - 1], dp[i - x] + cost[i])
            dp = next_dp

        return dp[n]