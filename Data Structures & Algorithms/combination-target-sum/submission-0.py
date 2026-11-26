class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, sol = [], []


        def dfs(i, curr_sum):
            if curr_sum == target:
                res.append(sol[:])
                return

            if curr_sum > target or i >= len(nums):
                return 

            # move on to next number
            dfs(i + 1, curr_sum)

            # append current number to solution
            sol.append(nums[i])

            # stay at current number
            dfs(i, curr_sum + nums[i])
            sol.pop()

            

        dfs(0, 0)
        return res