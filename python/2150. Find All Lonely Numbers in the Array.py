class Solution:
    def findLonely(self, nums: list[int]) -> list[int]:
        res=[]
        c=Counter(nums)
        for k,v in c.items():
            if c[k]==1:
                if c[k-1]==0 and c[k+1]==0:
                    res.append(k)
        return res
