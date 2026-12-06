class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total_sum = sum(nums)
        memo = {}

        def dfs(i, curr_sum):
            if i == len(nums) and curr_sum != target:
                return 0     
            if i == len(nums) and curr_sum == target:
                return 1     
            if (i, curr_sum) in memo:
                return memo[(i, curr_sum)]


            memo[(i, curr_sum)] = 0

            add = dfs(i + 1, curr_sum + nums[i])
            subtract = dfs(i + 1, curr_sum - nums[i])

            memo[(i, curr_sum)] = add + subtract

            return memo[(i, curr_sum)]

        return dfs(0, 0)


        