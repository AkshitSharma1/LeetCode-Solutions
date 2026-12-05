class Solution:
    def numRescueBoats(self, nums: list[int], limit: int) -> int:
        nums.sort()
        l = 0
        n = len(nums)
        r = n-1
        boat_count=0
        while l<=r:
            if l==r: 
                boat_count+=1
                break
            boat_count+=1

            if nums[r]>limit: return -1
            r-=1
            if nums[l] + nums[r+1]<=limit:
                l+=1
        return boat_count
        