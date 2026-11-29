class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        memo = [None] * len(s)
        def dfs(i):
            if i == len(s):
                return True
            if memo[i] != None:
                return memo[i]

            for w in wordDict:
                if s[i:i + len(w)] == w:
                    if dfs(i + len(w)):
                        memo[i] = True
                        return memo[i] 

            memo[i] = False
            return memo[i]


        return dfs(0)
        