class  Solution:
    def partition(self,s:str) -> list[list[int]]:
        res = []
        path = []
        def backtrack(start_index):
            #1.终止条件：整个字符串分割完成
            if start_index == len(s):
                res.append(path.copy())
                return

            #2.遍历所有可能的切割位置
            for  i in range(start_index,len(s)):

                #3.截取当前子串
                sub = s[start_index:i + 1]

                #4.如果不是回文串，跳过
                if sub != sub[::-1]:
                    continue

                #5.回溯
                path.append(sub)
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return res

if __name__ == '__main__':
    s = "abc"
    print(Solution().partition(s))