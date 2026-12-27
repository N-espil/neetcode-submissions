class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans, left = 0, 0
        data = dict()
        for right, _ in enumerate(s):
            data[s[right]] = data.get(s[right], 0) + 1

            while (right - left + 1) - max(data.values()) > k:
                data[s[left]] -= 1
                left += 1

            ans = max(ans, right - left + 1)
        return ans