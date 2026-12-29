class Solution:
    def generateParenthesis(self,n:int) -> list[str]:
        res = []
        path = []
        def backtrack(left,right):
            #1.终止条件：已经放了n对括号
            if len(path) == 2 * n:
                res.append("".join(path))
                return

            #2.左括号还没用完，可以继续放
            if left < n:
                path.append("(")
                backtrack(left+1,right)
                path.pop()

            #3.右括号数量少于左括号，才可以放
            if right < left:
                path.append(")")
                backtrack(left,right+1)
                path.pop()

        backtrack(0,0)
        return res
