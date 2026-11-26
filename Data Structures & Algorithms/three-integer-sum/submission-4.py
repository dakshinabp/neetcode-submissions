class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
       
        res = []

        for i, n in enumerate(nums):
            if n == nums[i - 1] and i != 0:
                continue
            r = len(nums) - 1
            l = i + 1
            while l < r:
                if (n + nums[l] + nums[r]) < 0:
                    l += 1
                elif (n + nums[l] + nums[r]) > 0:
                    r -= 1
                else:
                    res.append([n, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                    while nums[r] == nums[r + 1] and r > l:
                        r -= 1
        return res
        