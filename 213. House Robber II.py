class Solution:
    def rob(self, nums):

        n = len(nums)

        # Base case
        if n == 1:
            return nums[0]

        # Helper function: House Robber I
        def rob_linear(arr):

            prev2 = 0
            prev1 = 0

            for num in arr:

                pick = num + prev2

                not_pick = prev1

                curr = max(pick, not_pick)

                prev2 = prev1
                prev1 = curr

            return prev1

        # Case 1: Exclude last house
        case1 = rob_linear(nums[:-1])

        # Case 2: Exclude first house
        case2 = rob_linear(nums[1:])

        return max(case1, case2)
