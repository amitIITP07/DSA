class Solution:
    def climbStairs(self, n):

        # Base cases
        if n <= 2:
            return n

        # Create DP array
        dp = [0] * (n + 1)

        dp[1] = 1
        dp[2] = 2

        # Bottom-Up Approach
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]
