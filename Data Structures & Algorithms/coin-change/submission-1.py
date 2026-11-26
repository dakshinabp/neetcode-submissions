class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        memo = {}
        # keep subtracting i until its not less than 0
        def dfs(i):
            if i == 0:
                return 0
            if i < 0:
                return float("inf")
            if i in memo:
                return memo[i]
            

            best = float("inf")
            for coin in coins:
                option = 1 + dfs(i - coin)
                best = min(best, option)
            memo[i] = best
            return best

        if dfs(amount) == float("inf"):
            return -1
        else:
            return dfs(amount)

