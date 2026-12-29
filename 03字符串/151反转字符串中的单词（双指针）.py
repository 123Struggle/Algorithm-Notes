# 1. 先去掉前后多余空格，再去除单词之间多余空格
# 2. 把整个字符串反转
# 3. 再单独反转每个单词

class Solution:
    def reverseWords(self, s: str) -> str:
        # 第一步：转为列表，字符串不可变
        arr = list(s)
        n = len(arr)

        #1.移除空格
        def remove_space():
            left = 0
            right = 0
            while right < n:
                #跳过所有空格
                while right < n and arr[right] == " ":
                    right += 1
                #把非空格字符向前移动
                while right < n and arr[right] != " ":
                    arr[left] = arr[right]
                    left += 1
                    right += 1
                #单词后面加一个空格
                while right < n and arr[right] == " ":
                    right += 1
                if right < n:
                    arr[left] = ' '
                    left += 1
            return left

        length = remove_space()


        #2.双指针反转
        def reverse(l,r):
            while l < r:
                arr[l], arr[r] = arr[r], arr[l]
                l += 1
                r -= 1
        reverse(0,length - 1)

        #3.逐个反转每个单词
        start = 0
        for i in range(length):
            if arr[i] == " ":
                reverse(start,i-1)
                start = i + 1

        #反转最后一个单词
        reverse(start,length - 1)

        return "".join(arr[:length])

# 本地测试
if __name__ == "__main__":
    sol = Solution()
    s = input()
    print(sol.reverseWords(s))
