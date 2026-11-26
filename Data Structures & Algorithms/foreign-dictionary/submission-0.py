class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        preMap = {}

        for word in words:
            for c in word:
                if c not in preMap:
                    preMap[c] = []

        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]

            for j in range(min(len(w1), len(w2))):
                if w1[j] != w2[j]:
                    preMap[w1[j]].append(w2[j])
                    break
                
            if len(w2) < len(w1) and w1[:len(w2)] == w2:
                return ""

        visited = set()
        done = set()
        res = []

        def dfs(c):
            if c in done:
                return True
            if c in visited:
                return False

            visited.add(c)

            for pre in preMap[c]:
                if not dfs(pre):
                    return False

            res.append(c)
            done.add(c)
            return True

        for c in preMap:
            if not dfs(c):
                return ""

        res.reverse()
        return "".join(res)

        








