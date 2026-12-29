class Solution:
    def reverseStr(self,s:str,k:int) -> str:
        #字符串不可变，先转列表方便修改
        arr = list(s)
        n = len(arr)
        #步长为2K，每次处理一段2K长度的区间
        for i in range(0,n,2 * k):
            #左边界
            left = i
            #右边界
            right = min(i + k - 1, n - 1)
            #双指针反转[left,right]区间字符
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
        #列表转回字符串返回
        return "".join(arr)
if __name__=="__main__":
    sol = Solution()
    s = input()
    k = int(input())
    print(sol.reverseStr(s,k))