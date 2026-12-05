class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPallindrome(l,r):
            #checks if pallindrome, if not -> returns False along with indices which do not match
            while l<r and s[l]==s[r]:
                l+=1
                r-=1
            
            if l>=r:
                return True,l,r
            
            return False,l,r
        n = len(s)
        is_pallindrome,l_new,r_new = isPallindrome(0,n-1)
        if is_pallindrome: return True

        return isPallindrome(l_new+1,r_new)[0] or isPallindrome(l_new,r_new-1)[0]