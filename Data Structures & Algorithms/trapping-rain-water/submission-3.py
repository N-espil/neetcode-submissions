class Solution:
    def trap(self, height: list[int]) -> int:
        ans = 0
        l_max = [0 for i in range(len(height))]
        r_max = [0 for i in range(len(height))]
        
        l_max[0] = height[0]
        for i in range(1, len(height)):
            l_max[i] = max(l_max[i - 1], height[i])
        
        r_max[-1] = height[-1]
        for i in range(len(height) - 2, 0, -1):
            r_max[i] = max(height[i], r_max[i + 1])
        
        for i in range(1, len(height) - 1):
            ans += min(l_max[i], r_max[i]) - height[i]
        return ans