class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return Counter(s)==Counter(t)
        # return sorted(s)== sorted(t)
        if len(s)!=len(t):
            return False
        #declaring hashmaps
        CountT,CountS={},{}
        for i in range(len(s)):
            CountT[t[i]]=1+CountT.get(t[i],0)
            CountS[s[i]]=1+CountS.get(s[i],0)
        for c in CountT:
            if CountT[c] != CountS.get(c,0):
                return False
        return True
        