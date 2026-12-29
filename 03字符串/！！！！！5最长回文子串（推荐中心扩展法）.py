class Solution:
    def longestPalindrome(self, s: str) -> str:
        #保存目前找到的最长回文子串
        res = ""

        #从中心往两边扩展
        def expand(left, right):
            #左右字符相等，就继续扩展
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1

            #循环结束时，左右指针已经越过合法回文范围
            return s[left+1:right]

        #遍历每一个可能的中心
        for  i in range(len(s)):

            #情况1：奇数长度回文串
            s1 = expand(i,i)

            #情况2：偶数长度的回文串
            s2 = expand(i,i + 1)

            #更新最长回文子串
            if len(s1) > len(res):
                res = s1


            if len(s2) > len(res):
                res = s2

        return res

if __name__ == "__main__":
    sol = Solution()
    print(sol.longestPalindrome("babad"))
    print(sol.longestPalindrome("cbbd"))