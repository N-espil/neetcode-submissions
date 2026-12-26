class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        valid  = {'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','0','1','2','3','4','5','6','7','8','9'}
        while i < j:
            if s[i].lower() not in valid:
                i +=1
                continue
            if s[j].lower() not in valid:
                j -=1
                continue
            if s[i].lower() != s[j].lower():
                return False
            i+=1
            j-=1
        
        return True