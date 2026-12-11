class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        dp1 = [0] * n
        dp1[0] = 0
        dp1[1] = nums[0]

        for i in range(2, n):
            pick = nums[i - 1] + dp1[i - 2]
            not_pick = dp1[i - 1]
            dp1[i] = max(pick, not_pick)

        first = dp1[n - 1]

        dp2 = [0] * (n + 2)

        for i in range(n - 1, 0, -1):
            pick = nums[i] + dp2[i + 2]
            not_pick = dp2[i + 1]
            dp2[i] = max(pick, not_pick)

        second = dp2[1]

        return max(first, second)


        