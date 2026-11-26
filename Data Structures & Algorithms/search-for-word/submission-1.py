class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        path = set()

        # r, c is the position of the board that we're at
        # i tells us the current character within our target word that we're looking for 
        def dfs(r, c, i):
            # but doesnt i start with 0??
            if i == len(word):
                return True 
            # out of bounds, if the character in word does not match the character in the board, and   if the character is already in path
            if (r < 0 or c < 0 or r >= rows or c >= cols or word[i] != board[r][c] or (r,c) in path):
                return False

            path.add((r, c))
            res = (dfs(r + 1, c, i + 1) or 
                    dfs(r - 1, c, i + 1) or 
                    dfs(r, c + 1, i + 1) or 
                    dfs(r, c - 1, i + 1))
            
            path.remove((r, c))
            return res

        for r in range(rows):
            for c in range(cols): 
                if dfs(r, c, 0): return True

        return False

            

