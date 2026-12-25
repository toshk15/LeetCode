class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        c=Counter(nums)
        res=[]
        for i,j in c.items():
            if j==2:
                res.append(i)
        return res
        
