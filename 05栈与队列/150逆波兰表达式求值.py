
class Solution:
    def evalRPN(self,tokens:list[str]) -> int:
        stack = []
        for t in tokens:
            if t in {"+","-","*","/"}:
                b = stack.pop()
                a = stack.pop()
                if t == "+":
                    res = a + b
                elif t == "-":
                    res = a - b
                elif t == "*":
                    res = a * b
                else:
                    res = int(a / b)
                stack.append(res)
            else:
                stack.append(int(t))
        return stack[0]



if __name__ == "__main__":
    input_str = input("请输入逆波兰表达式，空格分隔")
    tokens = input_str.split(" ")
    s  = Solution()
    ans = s.evalRPN(tokens)
    print(ans)