class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        count_zero=0
        count_one=0
        freq={}
        result=0
        for i in range(0,len(nums)):
            if nums[i] == 0:
                count_zero+=1
            if nums[i] == 1:
                count_one+=1
            
            diff=count_one-count_zero

            if diff == 0:
                result=max(result,i+1)

            if diff not in freq:
                   freq[diff]=i
            else:
                index=freq[diff]
                result=max(result,i-index)
        return result
            
            
            