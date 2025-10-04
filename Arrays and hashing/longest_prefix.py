from typing import List
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        """
        """
        min_lengthStr = min(strs, key=len)
        short_length = len(min_lengthStr)
        #print(short_length)
        i = 0
        while i < short_length:
            for s in strs:
                tempS = s
                si = s[i]
                strsi= strs[0][i]
                if s[i] != strs[0][i]:
                    return s[:i]
            i = i + 1
        return s[:i]
        

o = Solution()
print(o.longestCommonPrefix(["ab", "abc"]))
print(o.longestCommonPrefix(["ab", "a"]))
print(o.longestCommonPrefix(["flower","flow","flight"]))
print(o.longestCommonPrefix(["abcd","pqrs","xyz"]))