class Solution:
        def merge(self, arr: list[list[int]]) -> list[list[int]]:
            result=[]
            arr.sort(key=lambda x:x[0])
            # it will store first interval whose start is less than in whole array
            start1=arr[0][0]
            end1=arr[0][1]
            for i in range(1,len(arr)):
                start2=arr[i][0]
                end2=arr[i][1]
                
                # if interval is overlapping
                # merging condition
                if end1>=start2:
                    start1=start1
                    end1=max(end1,end2)
                # non merging condition 
                else:
                    result.append([start1,end1])
                    start1=start2
                    end1=end2
            result.append([start1,end1])
            return result   