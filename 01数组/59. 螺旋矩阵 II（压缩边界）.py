class Solution:
    def generateMatrix(self,n:int) -> list[list[int]]:
        mat = [[0] * n for _ in range(n)]   #记住，定义二维数组
        top,bottom = 0,n - 1
        left,right = 0,n - 1
        num = 1
        target = n * n
        while num <= target:
            #上行：
            for j in range(left,right + 1):
                mat[top][j] = num
                num += 1
            top += 1
            #右列
            for i in range(top,bottom + 1):
                mat[i][right] = num
                num += 1
            right -= 1

            #下行
            if top <= bottom:  #这个判断是必须的
                for j in range(right,left - 1,-1): #这个-1 表示从大到小进行遍历
                    mat[bottom][j] = num
                    num += 1
                bottom -= 1

            #左列
            if left <= right:
                for i in range(bottom,top - 1,-1):
                    mat[i][left] = num
                    num += 1
                left += 1
        return mat

if __name__=='__main__':
    sol = Solution()
    print(sol.generateMatrix(3))
    print("n=4: ")
    print(sol.generateMatrix(4))
