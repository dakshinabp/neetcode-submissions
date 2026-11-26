class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        memo = [-1] * (n + 1)
        def dfs(i):
            if i == n:
                return 1
            if i > n:
                return 0
            if memo[i]!= -1:
                return memo[i]
            
            # condition
            pick = dfs(i + 1)
            not_pick = dfs(i + 2)

            memo[i]= pick + not_pick
            return memo[i]

        for i in range(0, n):
            return dfs(i)
        