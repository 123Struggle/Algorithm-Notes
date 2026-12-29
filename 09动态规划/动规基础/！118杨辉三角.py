class Solution:
    def generate(self,numRows:int) -> list[list[int]]:
        #1.创建结果数组
        res = []

        #2.遍历每一行
        for i in range(numRows):
            #3.创建当前行，全部初始化为1
            row = [1] * (i + 1)

            #4.计算当前行中间的数字
            for  j in range(1,i):
                row[j] = res[i - 1][j - 1] + res[i - 1][j]

            #5.当前行加入结果数组
            res.append(row)

        #6.返回整个杨辉三角
        return res