from collections import defaultdict


class Solution:
    def canConstruct(self,str1:str, str2:str)->bool:
        hashmap = defaultdict(int)
        for c in str2:
            hashmap[c] += 1

        for x in str2:
            value = hashmap.get(x)
            print(value)
            print(type(value))
            if  not value:
                return False
            else:
                hashmap[x] -= 1

        return True

if __name__ == "__main__":
    sol = Solution()
    str1  = input("Enter a string: ")
    str2 = input("Enter another string: ")
    res = sol.canConstruct(str1, str2)
    print("yes"if res else "no")