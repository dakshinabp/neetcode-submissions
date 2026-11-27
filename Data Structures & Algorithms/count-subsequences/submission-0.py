class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        memo = [[-1] * (len(t) + 1) for _ in range(len(s) + 1)]
        def dfs(i, j):
            if j >= len(t):
                return 1
            if i >= len(s):
                return 0
            if memo[i][j] != -1:
                return memo[i][j]
            
            pick = 0
            if s[i] == t[j]:
                pick = dfs(i + 1, j + 1)
            not_pick = dfs(i + 1, j)

            memo[i][j] = pick + not_pick

            return memo[i][j]

        return dfs(0, 0)

            
            
            
