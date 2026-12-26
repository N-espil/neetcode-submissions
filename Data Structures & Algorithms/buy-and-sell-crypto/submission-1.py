class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        ans = 0
        r_max = [0] * len(prices)

        r_max[-1] = prices[-1]

        for i in range(len(prices) - 2, 0, -1):
            r_max[i] = max(prices[i], r_max[i + 1])

        for i in range(0, len(prices) - 1):
            ans = max(ans, (r_max[i + 1] - prices[i]))
        
        return ans