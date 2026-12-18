class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n=len(nums)
        result=[-1]*n
        for i in range(len(nums)):
            for j in range(i+1,i+n):
                elem=nums[j%n]
                if nums[i]<elem:
                    result[i]=elem
                    break
                
        return result
                

