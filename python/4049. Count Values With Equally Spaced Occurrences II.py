class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        d=defaultdict(list)
        res=0
        for i in range(len(nums)):
            d[nums[i]].append(i)
        for j in d.values():
            if len(j)<3:
                continue
            di=j[1]-j[0]
            f=True
            for i in range(1,len(j)):
                if j[i]-j[i-1]!=di:
                    f=False
                    break
            if f:
                res+=1
        return res
        
