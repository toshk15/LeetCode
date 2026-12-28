class Solution:
    def residuePrefixes(self, s: str) -> int:
        res=0
        ss=set()
        for i in range(len(s)):
            ss.add(s[i])
            if len(ss)==(i+1)%3:
                res+=1
        return res
