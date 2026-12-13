class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sum=0
        freq={}
        freq[0]=1
        count=0

        for i in range(0,len(nums)):
            sum+=nums[i]
            ques=sum-k
            if ques in freq:
              count+=freq[ques]
             
            freq[sum]=freq.get(sum,0)+1
             
             
        return count

             

            