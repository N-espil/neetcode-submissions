class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        s1_data = {}
        for s in s1:
            s1_data[s] = s1_data.get(s, 0) + 1
 
        left = 0
        s2_data = {}
        for right, v in enumerate(s2):
            s2_data[v] = s2_data.get(v, 0) + 1

            while (right - left + 1) == k:
                if all((s2_data.get(k, 0) - s1_data.get(k, 0)) == 0 for k in s2_data.keys()):
                    return True
                s2_data[s2[left]] -=1
                left +=1


        return False