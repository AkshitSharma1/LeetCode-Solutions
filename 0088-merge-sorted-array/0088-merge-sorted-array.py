class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p1 = m-1
        p2 = n-1
        for r in range(n+m-1,-1,-1):
            if p1==-1 or p2==-1: break
            
            if  nums1[p1]>nums2[p2]:
                nums1[r] = nums1[p1]
                p1-=1
            else:
                nums1[r] = nums2[p2]
                p2-=1
        

        if p1==-1:
            while p2>=0:
                nums1[r] = nums2[p2]
                p2-=1
                r-=1
        else:
            while p1>=0:
                nums1[r] = nums1[p1]
                p1-=1
                r-=1
        