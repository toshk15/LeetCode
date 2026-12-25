class Solution:
    def stringHash(self, s: str, k: int) -> str:
        res=[]
        n=len(s)
        for i in range(0,n,k):
            sum_l=0
            for j in range(i,i+k):
                sum_l+=(ord(s[j])-ord('a'))
            has=sum_l%26
            nchar=chr(ord('a')+has)
            res.append(nchar)
        return "".join(res)
