class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        data = {}

        for i in range(len(s)):
            data[s[i]] = data.get(s[i], 0) + 1
            data[t[i]] = data.get(t[i], 0) - 1
        
        if any(v != 0 for v in data.values()):
            return False
        return True
