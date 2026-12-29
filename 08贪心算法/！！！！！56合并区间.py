'''
1.按照左端点进行排序
2.遍历剩余区间
'''
class Solution:
    def merge(self,intervals:list[list[int]]) -> list[list[int]]:
        #1.按照区间左端点进行排序
        intervals.sort()

        #2.创建结果数组
        res = [intervals[0]]

        #3.遍历剩余区间
        for start,end in intervals[1:]:
            #4.判断是否重叠
            if start <= res[-1][1]:
                res[-1][1] = max(res[-1][1],end)

            else:
                res.append([start,end])
        return res
if __name__=='__main__':
    s=Solution()
    intervals=[[1,3],[2,6],[8,10],[15,18]]
    print(s.merge(intervals))