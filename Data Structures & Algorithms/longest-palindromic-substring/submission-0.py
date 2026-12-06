class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) == 1:
            return s

        res = ""
        def dfs(left, right):
            nonlocal res
            if right >= len(s) or left < 0:
                return
            if s[left] != s[right]:
                return
            if len(s[left:right + 1]) > len(res):
                res = s[left:right + 1]
            dfs(left - 1, right + 1)

            return res

        for i in range(len(s)):
            dfs(i, i)
            dfs(i, i + 1)

        return res

            


        