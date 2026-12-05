class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans = []
        nums.sort()
        i = 0
        target=0
        n = len(nums)
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]: continue
            l = i+1
            r = n-1
            while l<r:
                curr_sum = nums[i] + nums[l] + nums[r]
                if curr_sum>target:
                    r-=1
                elif curr_sum<target:
                    l+=1
                else:
                    ans.append([nums[i],nums[l],nums[r]])
                    curr_l_value = nums[l]
                    curr_r_value = nums[r]
                    while l<r and nums[l]==curr_l_value: l+=1
                    while l<r and  nums[r]==curr_r_value: r-=1
        return ans