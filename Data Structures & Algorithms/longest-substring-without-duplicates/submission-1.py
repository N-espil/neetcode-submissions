class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0
        seen = set()
        left = 0
        for right, _ in enumerate(s):
            while s[right] in seen:
                seen.remove(s[left])
                left +=1
            seen.add(s[right])
            ans = max(ans, right - left + 1)
            
        return ans