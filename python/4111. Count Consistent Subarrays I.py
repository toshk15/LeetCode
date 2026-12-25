class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        res=0
        n=len(nums)
        for i in range(n):
            aux=nums[i]
            for j in range(i,n):
                nums[i]&=nums[j]
                aux=min(aux,nums[j])
                if nums[i]==aux:
                    res+=1
        return res
