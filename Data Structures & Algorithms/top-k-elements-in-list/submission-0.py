from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for i in nums:
            d[i] += 1
        tup = sorted(d.items(), key=lambda x: x[1])
        l = []
        i = 0
        leng = len(tup)
        while i < k:
            l.append(tup[leng-i-1][0])
            i += 1
        return l