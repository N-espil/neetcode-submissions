class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        for i, v in enumerate(nums):
            target = -v
            l = i + 1
            r = len(nums) - 1

            while l < r:
                cur = nums[l] + nums[r]
                if cur == target:
                    if [nums[i], nums[l], nums[r]] not in ans:
                        ans.append([nums[i], nums[l], nums[r]])  
                if cur < target:
                    l +=1
                else:
                    r -=1
        return ans
