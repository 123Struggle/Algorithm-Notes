'''
变量	含义
end	当前区间最远必须到达的位置
start	当前区间的起始位置

另外，我们需要先记录每个字母最后一次出现的位置。
'''


class Solution:
    def partitionLabels(self,s:str) ->  list[int]:

        #1.记录每个字符最后出现的位置(字典)
        last = {}

        for i in range(len(s)):
            last[s[i]] = i

        res = []
        start , end = 0,0

        #2.遍历字符串
        for i in  range(len(s)):
            end = max(end,last[s[i]])

            #如果遍历到了区间边界，就可以切割
            if i == end:
                res.append(end - start + 1)
                start = i + 1
        return res

