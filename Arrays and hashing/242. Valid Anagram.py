from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        slen = len(s)
        tlen = len(t)
        sInd = 0
        tInd = 0

        if slen != tlen:
            return False
        
        if slen == 0 and tlen == 0:
            return True
        
        jdic = []

        for j in range (0,tlen):
            jdic.append(t[j])
        
        count = 0
        for i in range (0,slen):

           
            if s[i] in jdic:   # ✅ check existence
                jdic.remove(s[i])  # directly remove instead of index+del
                count += 1
            else:
                return False   

        if count == slen:
            return True
        else:
            return False
        """
        default_dict = defaultdict(list)
        scount = [0] * 26
        tcount = [0] * 26
        
        for sitem in s:
            scount[ord(sitem)-ord('a')] += 1
        
        keys = tuple(scount)
        default_dict[keys].append(s)

        for titem in t:
            tcount[ord(titem)-ord('a')] += 1
        
        keyt = tuple(tcount)
        default_dict[keyt].append(t)

        count = len(default_dict)

        if count == 1:
            return True
        else:
            return False
        

