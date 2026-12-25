class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        res=0
        if len(nums)==1:
            return 1
        if nums[0]>=nums[1]:
            res+=1
        if nums[-1]>=nums[-2]:
            res+=1
        for i in range(1,len(nums)-1):
            avg=(nums[i-1]+nums[i+1])/2
            print(avg)
            if nums[i]>=avg:
                res+=1
        return res
