class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        nodelete=arr[0]
        onedelete=arr[0]
        ans=arr[0]

        for i in range(1,len(arr)):
            # in onedelete currenly we are taking previous 
            onedelete=max(nodelete,onedelete+arr[i])
            nodelete=max(nodelete+arr[i],arr[i])
            ans=max(ans,max(onedelete,nodelete))
            
        return ans