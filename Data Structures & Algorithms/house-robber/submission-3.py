class Solution:
    def rob(self, nums: List[int]) -> int:
        
        memo = [-1] * (len(nums))

        def dfs(i):
            if i >= len(nums):
                return 0
            if memo[i] != -1:
                return memo[i]

            # condition
            pick = nums[i] + dfs(i + 2)
            not_pick = dfs(i + 1)

            memo[i] = max(pick, not_pick)
            return memo[i]

        return dfs(0)


        