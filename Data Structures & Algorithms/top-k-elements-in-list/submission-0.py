class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for i in nums:
            if i not in hashmap:
                hashmap[i] = 1
            else:
                hashmap[i] += 1

        # sort hashmap values from greatest to lowest
        sorted_list = sorted(hashmap.items(), reverse=True, key = lambda i:i[1])

        ans = sorted_list[:k]
        res = []
        for i in ans:
            res.append(i[0])
        
        return res

       


