from collections import defaultdict

def isAnagram(s:str,t:str) -> bool:
    if len(s)!=len(t):
        return False
    '''
    `defaultdict` 在 Python 的 `collections` 模块里，是加强版的字典 dict。
    - `defaultdict(int)`：不存在的 key 默认值是 `0`（计数最常用！就是我们 242 题用的）
    - `defaultdict(list)`：不存在的 key 默认值是空列表 `[]`
    - `defaultdict(set)`：默认是空集合 `set()`
    '''
    dic = defaultdict(int)
    for c in s:
        dic[c] += 1
    for c in t:
        dic[c] -= 1

    for c in dic.values():
        if c != 0:
            return False
    return True

