class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum_count = defaultdict(int) 
        prefix_sum_count[0] = 1
        ans = 0
        n = len(nums)
        curr_sum=0
        for r in range(n):
            curr_sum+=nums[r]
            diff = curr_sum-k
            ans+=prefix_sum_count[diff]
            prefix_sum_count[curr_sum]+=1
        return ans