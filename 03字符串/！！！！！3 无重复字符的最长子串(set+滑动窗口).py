'''
    滑动窗口有点双指针那种味道
'''

def lengthOfLongestSubstring(self,s:str)->int:
    char_set =  set()
    left = 0
    right = 0
    res = 0

    for right in range(len(s)):
        #如果当前字符已经在窗口
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        #将当前字符加入窗口
        char_set.add(s[right])

        #更新最长长度
        res = max(res, right - left + 1)
    return res



# 测试程序
if __name__ == "__main__":
    s = "abcabcbb"

    ans = lengthOfLongestSubstring(s)

    print(ans)  # 3
