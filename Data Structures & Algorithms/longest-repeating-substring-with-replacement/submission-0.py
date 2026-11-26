class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        countMap = {}
        res = 0 #longest substring with k character replacements
        l = 0

        for r in range(len(s)):
            countMap[s[r]] = 1 + countMap.get(s[r], 0)

            # check if window length is valid 
            while (r - l + 1) - max(countMap.values()) > k:
                countMap[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)

        return res
