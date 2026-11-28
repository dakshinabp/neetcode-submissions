class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        larger_word = max(len(word1), len(word2))
        memo = [[-1] * (larger_word + 1) for _ in range(larger_word + 1)]
        def dfs(i, j):
            if i >= len(word1): return len(word2) - j
            if j >= len(word2): return len(word1) - i
            if memo[i][j] != -1:
                return memo[i][j]

            if word1[i] == word2[j]:
                return dfs(i + 1, j + 1)

            insert = 1 + dfs(i, j + 1)
            delete = 1 + dfs(i + 1, j)
            replace = 1 + dfs(i + 1, j + 1)

            memo[i][j] = min(insert, delete, replace)
            return memo[i][j]

        return dfs(0, 0)
        