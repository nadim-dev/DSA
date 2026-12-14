class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        i=0
        j=0
        results=[]
        while i < len(firstList) and j<len(secondList):
            # first list interval
            start1=firstList[i][0]
            end1=firstList[i][1]
            # second list interval
            start2=secondList[j][0]
            end2=secondList[j][1]
             
            # condition of intersection
            if (end1>=start2 and end1<=end2) or (end2>=start1 and end2<=end1):
                if end1<=end2:
                    results.append([max(start1,start2),end1])
                    i+=1
                else:
                    results.append([max(start1,start2),end2])
                    j+=1
            else:
                if end1<end2:
                    i+=1
                else:
                    j+=1
            

        return results