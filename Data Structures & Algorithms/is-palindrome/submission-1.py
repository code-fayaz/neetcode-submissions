class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=len(s)
        result=[]
        for i in s:
            if ('A'<= i<='Z') or ('a'<= i<='z') or ('0'<=i<='9'):
                result.append(i.lower())
        # return result==result[::-1]
        l,r=0,len(result)-1
        while l<=r:
            if result[l]!=result[r]:
                return False
            l+=1
            r-=1
        return True
