class Solution:
    def exist(self,board,word):
        m = len(board)
        n = len(board[0])

        def backtrack(row,col,index):
            #1.越界或者字符不匹配
            if(row < 0 or row >= m or col < 0 or col >= n or
            board[row][col] != word[index]):
                return False

            #2.找到完整单词
            if index == len(word) - 1:
                return True

            #3.标记当前位置，防止重复使用
            temp = board[row][col]
            board[row][col] = "#"

            #4.向四个方向搜索
            if (backtrack(row + 1, col, index + 1) or
                backtrack(row - 1, col, index + 1) or
                backtrack(row, col + 1, index + 1) or
                backtrack(row, col - 1, index + 1)):

                board[row][col] = temp
                return True


            #5.撤销选择
            board[row][col] = temp
            return False

        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0):
                    return True

        return False
