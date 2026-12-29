from collections import Counter

class Solution:
    def findAnagrams(self,s:str,p:str) -> list[int]:
        res = []
        n = len(p)
        if len(s) < n:
            return []

        p_counter = Counter(p) #统计每个字母的个数
        window_count = Counter(s[:n])  #当前窗口每个字母的个数

        if window_count == p_counter:
            res.append(0)

        for right in range(n,len(s)):
            window_count[s[right]] += 1

            left = right - n
            window_count[s[left]] -= 1

            if window_count[s[left]] == 0:
                del window_count[s[left]]
            if window_count == p_counter:
                res.append(left + 1)

        return res

