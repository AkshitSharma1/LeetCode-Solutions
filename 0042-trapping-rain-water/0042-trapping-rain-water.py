class Solution:
    def trap(self, height: list[int]) -> int:
        left_max = height[0]
        n = len(height)
        right_max = height[n-1]
        l = 0
        ans = 0
        r = n-1
        while l<=r:
            left_max = max(left_max,height[l])
            right_max = max(right_max,height[r])
            if left_max<right_max:
                ans += left_max-height[l]
                l+=1
            else:
                ans+=right_max-height[r]
                r-=1
        return ans