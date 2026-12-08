class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)

        seqs = defaultdict(list)

        for n in nums:
            if n-1 in nums_set:
                continue
            else:
                if n not in seqs.keys():
                    seqs[n].append(n)
            

        for n in seqs.keys():
            m = n+1
            while m in nums_set:
                seqs[n].append(m)
                m += 1
        
        l = 0
        for v in seqs.values():
            if len(v) > l:
                l = len(v)

        return l