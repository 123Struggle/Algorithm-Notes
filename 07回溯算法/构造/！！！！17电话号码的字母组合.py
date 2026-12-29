
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        #电话按键映射
        phone_map = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }
        res = []

        def backtrack(index,path):
            #终止条件:path长度和数字一样，收集答案
            if index == len(digits):
                res.append(path)
                return

            #取出当前数字对应的字母
            chars = phone_map[digits[index]]
            for c in chars:
                backtrack(index+1,path+c)  #选这个字母，去下一层

        backtrack(0,"")
        return res

if __name__ == '__main__':
    sol = Solution()
    print(sol.letterCombinations("23"))



'''
res = []
path = []

def backtrack(index):
    if index == len(digits):
        res.append("".join(path))
        return

    chars = phone_map[digits[index]]

    for c in chars:
        path.append(c)       # 1. 做出选择
        backtrack(index + 1) # 2. 递归
        path.pop()           # 3. 撤销选择

backtrack(0)
return res
'''