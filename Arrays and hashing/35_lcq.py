from typing import List
"""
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


class Solution:
    def romanToInt(self, s: str) -> int:
        d = {'I': 1, 'V':5, 'X':10, 'L':50, 'C':100, 'D': 500, 'M':1000}
        summ = 0
        n = len(s)
        i = 0
        
        while i < n:
            if i < n - 1 and d[s[i]] < d[s[i+1]]:
                print("s[i]", s[i])
                print("s[i+1]" + s[i+1])
                summ += d[s[i+1]] - d[s[i]]
                i += 2
            else:
                summ += d[s[i]]
                i += 1
        
        return summ        
        

o = Solution()
print(o.romanToInt("MCMXCII"))
"""
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        size = len(nums)
        res = [0] * 2 * size
        i = 0
        counter = 0
        print(2 * size)
        while i < 2 * size:
            if counter < size:
                res[i] = nums[counter]
                counter += 1
            if counter == size:
                res[i] = nums[0]
                counter = 0
              
            
            i += 1

            
        return res
        
o = Solution()
print(o.getConcatenation([1,2,1]))