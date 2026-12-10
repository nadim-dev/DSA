class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        # def max_positive_sum(nums):
        #      max_ending=nums[0]
        #      ans=nums[0]
        #      for i in range                      
           
        # =max_positive_sum(nums)
        max_ending=nums[0]
        min_ending=nums[0]
        max_sum=nums[0]
        min_sum=nums[0]

        for i in range(1,len(nums)):
            max_ending=max(max_ending+nums[i],nums[i])
            min_ending=min(min_ending+nums[i],nums[i])
            max_sum=max(max_sum,max_ending)
            min_sum=min(min_sum, min_ending)

        if abs(max_sum) > abs(min_sum):   
             return abs(max_sum)
        else:
             return abs(min_sum)