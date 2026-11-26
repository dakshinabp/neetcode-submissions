class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]


        memo = [-1] * (len(nums) + 1)
        def first(i):
            if i == len(nums) - 1:
                return 0
            if i >= len(nums):
                return 0
            if memo[i] != -1:
                return memo[i]

            pick = nums[i] + first(i + 2)
            not_pick = first(i + 1)

            memo[i] = max(pick, not_pick)
            return memo[i]

        memo2 = [-1] * (len(nums) + 1)
        def last(i):
            if i == 0:
                return 0
            if i < 0:
                return 0
            if memo2[i] != -1:
                return memo2[i]

            pick = nums[i] + last(i - 2)
            not_pick = last(i - 1)

            memo2[i] = max(pick, not_pick)
            return memo2[i]

        return max(first(0), last(len(nums)-1))

        