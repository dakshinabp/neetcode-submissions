class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        memo = [[-1] * (amount + 1) for _ in range(len(coins) + 1)]
        def dfs(i, remaining):
            if i >= len(coins) or remaining < 0:
                return 1e9
            if remaining == 0:
                return 0
            if memo[i][remaining] != -1:
                return memo[i][remaining]

            pick = 1e9
            if coins[i] <= remaining:
                pick = 1 + dfs(i, remaining - coins[i])
            not_pick = dfs(i + 1, remaining)

            memo[i][remaining] = min(pick, not_pick)
            return memo[i][remaining]

        if dfs(0, amount) >= 1e9:
            return -1
        else:
            return dfs(0, amount)

