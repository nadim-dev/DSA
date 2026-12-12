class Solution:
    def maxSubarraySumCircular(self, arr: list[int]) -> int:
        bestmaxend=arr[0]
        bestminend=arr[0]
        maxpart=arr[0]
        minpart=arr[0]
        ans=arr[0]
        arr_sum=sum(arr)
        for i in range(1,len(arr)):
             bestmaxend=max(bestmaxend+arr[i],arr[i])
             bestminend=min(bestminend+arr[i],arr[i])
             maxpart=max(bestmaxend,maxpart)
             minpart=min(minpart,bestminend)
        if minpart == arr_sum:
            ans=max(ans,maxpart)
            return ans
                 
        ans=max(ans,max(maxpart,arr_sum-minpart))    
        return ans