class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        nv=0
        np=0
        for i in range(1,len(nums)-1):
            cur=nums[i]
            prev=nums[i-1]
            next=nums[i+1]
            if cur>prev and cur>next:
                np+=cur
                #print("np",cur)
            if cur<prev and cur<next:
                nv+=cur
                #print("nv",cur)
        return np-nv
