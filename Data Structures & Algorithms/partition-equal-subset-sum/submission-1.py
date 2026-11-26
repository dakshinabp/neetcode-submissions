class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        
        subset_sum = sum(nums) // 2

        memo = [[None] * (subset_sum + 1) for _ in range(len(nums) + 1)]
        def dfs(i, subset_sum):
            if subset_sum == 0:
                return True
            if subset_sum < 0:
                return False 
            if i >= len(nums):
                return False
            if memo[i][subset_sum] != None:
                return memo[i][subset_sum]

            # condition
            pick = dfs(i + 1, subset_sum - nums[i])
            not_pick = dfs(i + 1, subset_sum)

            memo[i][subset_sum] = pick or not_pick
            return memo[i][subset_sum]

        return dfs(0, subset_sum)

