class Solution:
    def climbStairs(self, n: int) -> int:

        if n <= 2:
            return n
        
        memo = [-1] * (n + 1)
        def dfs(i):
            if i > n:
                return 0 
            if i == n:
                return 1
            if memo[i] != -1:
                return memo[i]

            one = dfs(i + 1)
            two = dfs(i + 2)

            memo[i] = one + two
            return memo[i]

        for i in range(0, n - 1):
            return dfs(i)

        