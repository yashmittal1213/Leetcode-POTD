import math
from typing import List


class Solution:

  def numOfWays(self, nums: List[int]) -> int:
    MOD = 10**9 + 7

    def count_ways(arr: List[int]) -> int:
      if len(arr) <= 2:
        return 1

      root = arr[0]
      left = [x for x in arr[1:] if x < root]
      right = [x for x in arr[1:] if x > root]

      interleavings = math.comb(len(left) + len(right), len(left)) % MOD
      return (interleavings * count_ways(left) * count_ways(right)) % MOD

    return (count_ways(nums) - 1) % MOD