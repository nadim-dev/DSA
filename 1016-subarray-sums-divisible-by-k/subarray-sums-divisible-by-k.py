class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        freq={}
        freq[0]=1
        sum=0
        count=0
        for i in range(0,len(nums)):
            sum+=nums[i]
            ques=sum%k
            if ques in freq:
                count+=freq[ques]
            freq[ques]=freq.get(ques,0)+1
        return count
