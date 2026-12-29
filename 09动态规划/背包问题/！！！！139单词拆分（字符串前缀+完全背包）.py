'''
第一步：定义 dp 01数组  dp[i] 表示字符串 s 的前 i 个字符能否被字典中的单词完整拆分。
第二步：状态转移

第三步：初始化
dp = [False] * (len(s) + 1)
dp[0] = True

第三步：遍历
for i in range(1, len(s) + 1):
    for word in wordDict:
        if i >= len(word):
            if dp[i - len(word)] and s[i - len(word):i] == word:
                dp[i] = True
                break
外层 i：依次判断字符串的前 1 个、前 2 个、前 3 个……字符能否拆分。
内层 word：尝试让字典中的每个单词成为当前前缀的最后一个单词。
i >= len(word)：当前字符串前缀必须足够长，才能放下这个单词。
break：只要找到一种可行拆分，就不需要继续尝试其他单词。

第四步：返回结果 return dp[len(s)]
'''
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n = len(s)

        # 1. 创建dp数组
        # dp[i]表示前i个字符能否被完整拆分
        dp = [False] * (n + 1)

        # 2. 初始化
        dp[0] = True

        # 3. 遍历字符串前缀长度
        for i in range(1, n + 1):

            # 4. 遍历字典中的每个单词
            for word in wordDict:

                # 当前前缀长度必须足够
                if i >= len(word):

                    # 前面能拆分，且最后一个单词匹配
                    if dp[i - len(word)] and s[i - len(word):i] == word:
                        dp[i] = True
                        break

        # 5. 返回结果
        return dp[n]


if __name__ == '__main__':
    sol = Solution()

    print(sol.wordBreak("leetcode", ["leet", "code"]))
    print(sol.wordBreak("applepenapple", ["apple", "pen"]))
    print(sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]))