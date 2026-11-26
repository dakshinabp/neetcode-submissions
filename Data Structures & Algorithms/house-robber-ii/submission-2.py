class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        memo1 = {}
        def first(i):
            # base case 
            if i >= (len(nums) - 1):
                return 0
            if i in memo1:
                return memo1[i]
            
            #condition 
            pick = nums[i] + first(i + 2)
            not_pick = first(i + 1)

            memo1[i] = max(pick, not_pick)

            return memo1[i]

        
        memo2 = {}
        def last(i):
            # base case 
            if i <= 0:
                return 0
            if i in memo2:
                return memo2[i]
            
            #condition 
            pick = nums[i] + last(i - 2)
            not_pick = last(i - 1)

            memo2[i] = max(pick, not_pick)

            return memo2[i]

        return max(first(0), last(len(nums) - 1))


        