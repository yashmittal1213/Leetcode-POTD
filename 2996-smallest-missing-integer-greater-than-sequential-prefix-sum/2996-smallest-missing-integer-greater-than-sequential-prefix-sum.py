class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        # Calculate sum of the longest sequential prefix
        prefix_sum = nums[0]
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1] + 1:
                prefix_sum += nums[i]
            else:
                break

        # Convert list to set for O(1) lookup speed
        num_set = set(nums)

        # Find the smallest missing integer >= prefix_sum
        candidate = prefix_sum
        while candidate in num_set:
            candidate += 1

        return candidate