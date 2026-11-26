class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        memo = [[-1] * (amount + 1) for _ in range(len(coins) + 1)]
        def dfs(i, remaining):
            if remaining == 0:
                return 1
            if remaining < 0:
                return 0
            if i >= len(coins):
                return 0
            if memo[i][remaining] != -1:
                return memo[i][remaining]

            # conditions
            pick = dfs(i, remaining - coins[i])
            not_pick = dfs(i + 1, remaining)

            memo[i][remaining] = pick + not_pick
            return memo[i][remaining]

        return dfs(0, amount)

