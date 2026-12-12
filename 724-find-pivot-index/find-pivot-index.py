class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        leftsum=0
        rightsum=0
        prefix_sum=[]
        prefix_sum.append(nums[0])
        for i in range(1,len(nums)):
            prefix_sum.append( prefix_sum[i-1]+nums[i])

        pivot_index=-1
        left_sum=0
        right_sum=0
        for i in range(0,len(prefix_sum)):
            if i==0:
                left_sum=0
                right_sum=prefix_sum[-1]-prefix_sum[i]
            elif i == len(prefix_sum) -1:
                right_sum=0
                left_sum=prefix_sum[-2]

            else:
                left_sum=prefix_sum[i-1]
                right_sum=prefix_sum[-1]-prefix_sum[i]
            
            if left_sum==right_sum:
                return i

        return pivot_index
             
            

