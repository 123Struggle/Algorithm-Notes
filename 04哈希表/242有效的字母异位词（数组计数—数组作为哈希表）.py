def isAnagram(s:str,t:str) -> bool:
    #长度不一样直接false
    if len(s)!=len(t):
        return False
    #26个小写字母
    count = [0]*26
    for c in s:
        count[ord(c)-ord('a')] += 1  #接收一个单个字符，返回它对应的 Unicode 编码（整数）
    for c in t:
        count[ord(c) - ord('a')] -= 1


    for num in count:
        if num != 0:
            return False
    return True

if __name__ == "__main__":
    print(isAnagram("anagram","nagaram"))
    print(isAnagram("rat","cat"))

