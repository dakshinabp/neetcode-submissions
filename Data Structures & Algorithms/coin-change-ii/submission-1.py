class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        memo = [[-1] * (amount +1) for _ in range(len(coins) + 1)]
        def dfs(remaining, i):
            if remaining == 0:
                return 1
            if remaining < 0:
                return 0
            if i > len(coins):
                return 0
            if memo[i][remaining] != -1:
                return memo[i][remaining]
   
            
            #condition 
            pick = 0
            if i < len(coins) and remaining >= coins[i]:
                pick = dfs(remaining - coins[i], i)
            not_pick = dfs(remaining, i + 1)

            memo[i][remaining] = pick + not_pick
            return memo[i][remaining]
        
       
        return dfs(amount, 0)

