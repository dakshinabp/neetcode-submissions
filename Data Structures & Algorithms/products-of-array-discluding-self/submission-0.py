class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        l_arr = [1] * n
        r_arr = [1] * n

        prefix = 1
        for i in range(n):
            l_arr[i] = prefix
            prefix *= nums[i]        

        postfix = 1
        for j in range(n - 1, -1, -1):
            r_arr[j] = postfix
            postfix *= nums[j]

        return [l*r for l,r in zip(l_arr, r_arr)]