class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        l = 0
        ans = 0
        curr_window = set()
        for r in range(n):
            while s[r] in curr_window:
                curr_window.remove(s[l])
                l+=1
            
            #we have a valid window now without duplicate characters, of size r-l+1
            ans = max(ans,r-l+1)
            curr_window.add(s[r])
        return ans