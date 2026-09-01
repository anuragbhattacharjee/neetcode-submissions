class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        t = []

        for i, n in enumerate(nums):
            t.append([n,i])
        
        t.sort()

        i = 0 
        j = len(nums) - 1

        while i < j:
            cur = t[i][0] + t[j][0]
            if cur == target:
                return [min(t[i][1],t[j][1]), max(t[i][1],t[j][1])]
            if cur < target:
                i += 1
            if cur > target:
                j -= 1
        
        
        
