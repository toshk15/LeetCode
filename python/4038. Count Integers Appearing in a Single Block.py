class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        d=defaultdict(int)
        res=0
        for i in range(len(nums)):
            if i==0 or nums[i-1]!=nums[i]:
                d[nums[i]]+=1
        for x in d.values():
            if x==1:
                res+=1
        return res
