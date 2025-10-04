from typing import List
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        length = len(nums)
        l=0
        r=length-1

        while l<r:
            t = l+r
            m = t//2
            if target == nums[m]:
                return m
            if target > nums[m]:
                l = m + 1
            else:
                r = m - 1
            
            if r-l == 1:
                return (r+l)//2 
        
        

o = Solution()
print(o.searchInsert([1,3,5,6], 2))
