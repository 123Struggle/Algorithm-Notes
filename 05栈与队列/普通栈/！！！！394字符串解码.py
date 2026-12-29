class Solution:
    def decodeString(self,s:str)->str:
        num_stack = [] #保存重复次数
        str_stack = [] #保存上一层的字符串

        num = 0   #当前读取的数字
        res = ""  #当前层的字符串

        for c in s:

            #1.遇到数字：计算重复次数
            if c.isdigit():
                num = num * 10 + int(c)


            #2.遇到左括号：保存当前状态
            elif c == "[":
                num_stack.append(num)
                str_stack.append(res)

                #重置变量，开始处理新的一层
                num = 0
                res = ""

            #3.遇到右括号，完成当前层解码
            elif c == "]":
                count = num_stack.pop()
                prev_str = str_stack.pop()

                #上一层字符串+当前字符串重复count次
                res = prev_str + res * count

            #4.遇到普通字母：直接拼接
            else:
                res += c
        return res
if __name__ == '__main__':
    s = "3[a2[c]]"
    solution = Solution()
    print(solution.decodeString(s))