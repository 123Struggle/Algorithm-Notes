'''
模仿1143最长公共子序列

注意dp[i][0] 以及 dp[0][j]的初始化
'''
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        # 1. 创建二维dp数组
        # dp[i][j]表示word1前i个字符转成word2前j个字符的最少操作次数
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # 2. 初始化第一列（删除操作）
        for i in range(m + 1):
            dp[i][0] = i

        # 3. 初始化第一行（插入操作）
        for j in range(n + 1):
            dp[0][j] = j

        # 4. 状态转移
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # 当前两个字符相同，不需要额外操作
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

                # 当前两个字符不同，选择最少操作次数
                else:
                    dp[i][j] = min(
                        dp[i - 1][j],      # 删除
                        dp[i][j - 1],      # 插入
                        dp[i - 1][j - 1]   # 替换
                    ) + 1

        # 5. 返回结果
        return dp[m][n]


if __name__ == '__main__':
    sol = Solution()

    print(sol.minDistance("horse", "ros"))
    print(sol.minDistance("cat", "cut"))
    print(sol.minDistance("", "abc"))