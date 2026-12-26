class Solution:
    def longestConsecutive(self, nums) -> int:
        ans = 0
        nums = set(nums)
        seen = set()

        def get_right_sequence(i):
            seen.add(i)
            if i not in nums:
                return 0
            return 1 + get_right_sequence(i+1)
        
        def get_left_sequence(i):
                    seen.add(i)
                    if i not in nums:
                        return 0
                    return 1 + get_left_sequence(i-1)
        
        for i in nums:
            if i in seen:
                continue
            cur = 1
            cur += get_right_sequence(i+1) + get_left_sequence(i-1)
            ans = max(ans, cur)

        return ans