class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        s=0
        sq=0
        for x in str(n):
            s+=int(x)
            sq+=(int(x)*int(x))
        return sq-s>=50
