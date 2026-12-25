class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        def binary(n):
            b=""
            while n:
                b=str(n%2)+b
                n//=2
            return b
        aa=binary(a)
        print(aa)
        bb=binary(b)
        print(bb)
        s1=aa.count('1')
        print(s1)
        s2=bb.count('1')
        print(s2)
        if int(s1)>=int(s2):
            return int(s1)*int(s2)
        else:
            return int(s2)//int(s1)
        
