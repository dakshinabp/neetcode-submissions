class Solution:
    def numDecodings(self, s: str) -> int:

        if s[0] == "0":
            return 0

        memo = [-1] * (len(s) + 1)
        def dfs(i):
            if i == len(s):
                return 1
            if i >= len(s):
                return 0 
            if memo[i] != -1:
                return memo[i]
            two = 0 
            if len(s) - i >= 2 and 10 <= int(s[i:i+2]) <= 26:
                two = dfs(i + 2)
            one = 0
            if s[i] != "0":
                one = dfs(i + 1)


            memo[i] = one + two
            return memo[i]

        return dfs(0)
        