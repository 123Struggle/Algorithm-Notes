#1.定义dp数组  dp[i][j]表示text1的前i个字符与text2的前j个字符的最长公共子序列长度
#2。状态转移方程（最重要）
'''
if text1[i - 1] == text2[j - 1]:
    dp[i][j] = dp[i - 1][j - 1] + 1
else:
    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
'''
#3初始化：
'''
m = len(text1)
n = len(text2)
dp = [[0] * (n + 1) for _ in range(m + 1)]
'''
#4.遍历
'''
for i in range(1, m + 1):
    for j in range(1, n + 1):'''

#5.返回结果
#return dp[m][n]

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]
if __name__ == '__main__':
    text1 = "abcde"
    text2 = "ace"
    print(Solution().longestCommonSubsequence(text1, text2))