class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=len(s)
        result=[]
        for i in s:
            if ('A'<= i<='Z') or ('a'<= i<='z') or ('0'<=i<='9'):
                result.append(i.lower())
        return result==result[::-1]
