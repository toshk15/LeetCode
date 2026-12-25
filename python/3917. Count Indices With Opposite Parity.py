class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        one=0
        zero=0
        for n in nums:
            if n%2:
                one+=1
            else:
                zero+=1
        o=0
        z=0
        res=[]
        for n in nums:
            if n%2:
                res.append(zero-z)
                o+=1
            else:
                res.append(one-o)
                z+=1
        return res
            
            
