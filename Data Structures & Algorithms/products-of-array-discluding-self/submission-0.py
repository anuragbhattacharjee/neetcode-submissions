class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        prefix_arr = [1] * l 
        suffix_arr = [1] * l
        for i,num in enumerate(nums):
            if i == 0:
                prefix_arr[i] = 1
                suffix_arr[l-1] = 1
            else: 
                prefix_arr[i] = prefix_arr[i-1] * nums[i-1]
                suffix_arr[l-1-i] = suffix_arr[l-i] * nums[l-i]

        return [a*b for a,b in zip(prefix_arr,suffix_arr)]
