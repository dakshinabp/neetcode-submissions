class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        memo = [[-1] * (len(nums)) for _ in range(len(nums) + 1)]

        def dfs(i, prev):
            if i >= len(nums):
                return 0
            if memo[prev + 1][i] != -1:
                return memo[prev + 1][i]


            not_pick = dfs(i + 1, prev)
            pick = 0
            if prev == -1 or nums[i] > nums[prev]:
                pick = 1 + dfs(i + 1, i)
            memo[prev + 1][i] = max(pick, not_pick)
            return memo[prev + 1][i]

        return dfs(0, -1)
            

        