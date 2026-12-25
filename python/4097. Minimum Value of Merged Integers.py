class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        res=[]
        n=len(nums)
        for i in range(0,n,2):
            res.append(int(str(nums[i])+str(nums[i+1])))
        return min(res)
    
