"""
1.用字典建立映射
2.遍历每一个字符，如果是右括号，（匹配失败，或者栈为空的时候，匹配失败）
3.全部进栈之后，检查栈是否为空
"""

class Solution:
    def isValid(self, s: str) -> bool:
        #建立映射，key是右括号，value是对应的左括号
        match = {')':'(',']':'[','}':'{'}
        #用列表模拟栈，存放左括号
        stack = []

        for c in s:
            #如果当前字符是右括号（在字典key里面）
            if c in match:
                #1.栈已经空了，但是来了右括号，没有左括号匹配
                #2.栈顶的左括号和当前右括号不匹配
                if not stack or stack[-1] != match[c]:
                    return  False
                #匹配成功，弹出栈顶左括号
                stack.pop()
            else:
                #当前是左括号，压入栈中，等待后面右括号匹配
                stack.append(c)


        return len(stack) == 0


if __name__ == "__main__":
    s = input("请输入括号字符串： ")
    sol = Solution()
    res = sol.isValid(s)
    print(res)