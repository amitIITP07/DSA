class Solution:
    def rob(self, nums):
        n = len(nums)

        # Base case
        if n == 0:
            return 0

        if n == 1:
            return nums[0]

        # Initialize variables
        prev2 = 0
        prev1 = 0

        # Tabulation with Space Optimization
        for i in range(n):

            pick = nums[i] + prev2

            not_pick = prev1

            curr = max(pick, not_pick)

            # Update variables
            prev2 = prev1
            prev1 = curr

        return prev1
