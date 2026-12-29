'''
只需要两个数组，
一个min_price用来记录历史的最低价格
一个res用来表示最大利润
'''

class Solution:
    def maxProfit(self,prices):
        min_price = float('inf')
        res = 0

        for price in prices:
            #更新历史最低价格
            min_price = min(min_price,price)

            #更新最大利润
            res = max(res,price-min_price)


        return res

if __name__ == '__main__':
    prices =  [7,1,5,3,6,4]
    res = Solution().maxProfit(prices)
    print(res)
