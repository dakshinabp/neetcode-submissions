class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        

    def addNum(self, num: int) -> None:
        # push into small heap and multiply number by -1 since python does not support max heaps 
        heapq.heappush(self.small, -1 * num)


        # the largest element in the small heap should be less than the smallest element in the large heap 
        if (self.small and self.large and self.large[0] < (self.small[0] * -1)):
            val = heapq.heappop(self.small)
            heapq.heappush(self.large, -1 * val)
        
        # elements in each list should be roughly the same (no more than a difference of 1)
        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop(self.small)
            heapq.heappush(self.large, -1 * val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    
    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return self.small[0] * -1
        if len(self.large) > len(self.small):
            return self.large[0]

        return (-1 * self.small[0] + self.large[0]) / 2









        
        