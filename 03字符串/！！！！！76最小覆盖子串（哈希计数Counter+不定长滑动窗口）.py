
from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # 1. 统计 t 中每个字符需要出现几次
        need = Counter(t)

        # 2. 记录当前窗口中字符出现的次数
        window = {}

        left = 0
        valid = 0  # 已满足次数要求的字符种类数 (作用：判断窗口是否合格)例如A满足  B不满足

        min_len = float('inf')
        start = 0  # 最短子串的起始位置（保存答案）

        # 3. 右指针不断扩大窗口
        for right in range(len(s)):
            c = s[right]
            window[c] = window.get(c, 0) + 1

            # 这个字符的数量刚好达到要求
            if c in need and window[c] == need[c]:
                valid += 1

            # 4. 当前窗口已经包含 t 的所有字符
            # 尝试移动 left，缩小窗口
            while valid == len(need):

                # 更新最短子串
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                # 准备移除左边的字符
                d = s[left]

                if d in need and window[d] == need[d]:
                        valid -= 1

                window[d] -= 1
                left += 1

        # 5. 返回答案
        if min_len == float('inf'):
            return ""

        return s[start:start + min_len]




if __name__=='__main__':
    s = "ADOBECODEBANC"
    t = "ABC"
    sol = Solution()
    print(sol.minWindow(s,t))