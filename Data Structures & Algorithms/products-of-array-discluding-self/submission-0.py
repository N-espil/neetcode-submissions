class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zero = []
        for n in nums:
            if n != 0:
                prod *= n
            else:
                zero.append(0)

        if len(zero) > 1:
            return [0 for i in range(len(nums))]

        ans = []

        for n in nums:
            if n == 0:
                ans.append(prod)
            elif zero:
                ans.append(0)
            else:
                ans.append(prod//n)
        
        return ans