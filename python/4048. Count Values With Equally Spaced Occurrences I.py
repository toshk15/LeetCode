class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        d=defaultdict(list)
        res=0
        for i,j in enumerate(nums):
            d[j].append(i)
        print(d)
        for i,j in d.items():
            if len(j)==3:
                #print(j)
                f=j[0]
                s=j[1]
                t=j[2]
                #print(f,s,t)
                if s-f==t-s:
                    res+=1
        return res
            
