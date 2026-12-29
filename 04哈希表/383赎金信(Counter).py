#Counter专门用来计数的字典子类
from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        c1 = Counter(ransomNote)
        c2 = Counter(magazine)
        print(c1)
        print(type(c1))
        return c1 <= c2


if __name__ == '__main__':
    sol = Solution()
    print(sol.canConstruct("aa", "ab"))